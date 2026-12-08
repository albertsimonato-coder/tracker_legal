"""Orchestrates a run and exposes the CLI (`python -m radar run ...`)."""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import re
import sys
from collections.abc import Collection
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

from radar.adapters import SourceError, get_adapter
from radar.classify import RuleClassifier, llm_available, llm_classify
from radar.models import Company, Opening, RawPosting
from radar.normalize import city_from_text, dedup_key, normalize_location, normalize_title
from radar.profile import load_profile
from radar.registry import load_registry, select_companies
from radar.render import render_pages
from radar.score import Scorer
from radar.store import Store, now_utc

log = logging.getLogger("radar")

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_WORKERS = 8
DEFAULT_DB = ROOT / "data" / "radar.sqlite"
DEFAULT_COMPANIES = ROOT / "companies.yaml"
DEFAULT_PROFILE = ROOT / "profile.yaml"
DEFAULT_DOCS = ROOT / "docs"
FIXTURES = ROOT / "tests" / "fixtures"


class RunResult:
    def __init__(self) -> None:
        self.run_id = 0
        self.sources_total = 0
        self.sources_ok = 0
        self.seen = 0
        self.new = 0
        self.closed = 0
        self.reopened = 0
        self.skipped = 0  # out of scope (profile.yaml `scope`)
        self.errors: dict[str, str] = {}


def build_opening(
    company: Company,
    raw: RawPosting,
    classifier: RuleClassifier,
    now: datetime,
    run_id: int,
    prefer_cities: Collection[str] = (),
) -> Opening:
    title_norm = normalize_title(raw.title)
    city, country = normalize_location(raw.location_raw, prefer=prefer_cities)
    if not raw.location_raw.strip():
        # no location at all: law firms often put the office in the title instead
        city, country = city_from_text(raw.title, prefer=prefer_cities)
    key = dedup_key(company.slug, title_norm, city)
    et, fn = classifier.classify(
        raw.title,
        raw.department,
        raw.description_snippet,
        raw.employment_type_raw,
        law_firm=company.group == "law_firm",
    )
    return Opening(
        dedup_key=key,
        company_slug=company.slug,
        company_name=company.name,
        group=company.group,
        priority=company.priority,
        external_id=raw.external_id,
        title=raw.title.strip(),
        title_norm=title_norm,
        location_raw=raw.location_raw,
        city=city,
        country=country,
        department=raw.department,
        posted_at=raw.posted_at,
        url=raw.url or str(company.careers_url),
        description_snippet=raw.description_snippet,
        employment_type_raw=raw.employment_type_raw,
        employment_type=et,  # type: ignore[arg-type]
        function=fn,  # type: ignore[arg-type]
        first_seen=now,
        last_seen=now,
        status="open",
        first_run_id=run_id,
    )


# Location text that names no place at all: "3 Locations", "Multiple locations", "EMEA", "Hybrid".
_VAGUE_LOCATION = re.compile(
    r"multiple|various|several|locations?|sites?|offices?|emea|europe|global|worldwide|"
    r"international|remote|hybrid|flexible|anywhere|tbc|tbd|n/?a|[^a-z]",
    re.I,
)


def names_unknown_place(o: Opening) -> bool:
    """The location says something, but neither a city nor a country the alias map knows.

    The target cities are always recognised (they are in the alias map with their
    spellings), so such a place is somewhere else: "Austin, Texas", "St Helier", "Mriehel"."""
    if o.city or o.country:
        return False
    return bool(_VAGUE_LOCATION.sub("", o.location_raw or ""))


def in_scope(o: Opening, scope: dict) -> bool:
    """Scope filter from profile.yaml; see the comment there."""
    if not scope or not scope.get("enabled"):
        return True
    if not scope.get("keep_unrecognised_places", True) and names_unknown_place(o):
        return False
    countries = set(scope.get("countries") or [])
    if countries:
        if o.country:
            if o.country not in countries:
                return False
        elif not scope.get("keep_unknown_country", True):
            return False
    cities = set(scope.get("cities") or [])
    if cities:
        if o.city and o.city != "Remote":
            if o.city not in cities:
                return False
        elif not scope.get("keep_unknown_city", True):
            return False
    if o.function in set(scope.get("exclude_functions") or []):
        return False
    if o.employment_type in set(scope.get("exclude_employment_types") or []):
        return False
    return True


def merge_into_store(
    store: Store,
    company: Company,
    postings: list[RawPosting],
    classifier: RuleClassifier,
    now: datetime,
    run_id: int,
    result: RunResult,
    scope: dict | None = None,
    prefer_cities: Collection[str] = (),
    out_of_scope_urls: set[str] | None = None,
) -> set[str]:
    """Apply one source's postings: insert new, refresh existing, reopen closed.

    Returns the dedup keys seen in this scan; the URLs of the postings the scope dropped are
    added to `out_of_scope_urls` when given."""
    seen: set[str] = set()
    for raw in postings:
        if not raw.title:
            continue
        fresh = build_opening(company, raw, classifier, now, run_id, prefer_cities)
        if not in_scope(fresh, scope or {}):
            result.skipped += 1
            if out_of_scope_urls is not None and raw.url:
                out_of_scope_urls.add(raw.url)
            continue
        if fresh.dedup_key in seen:
            continue  # same title+city listed twice (multiple reqs) -> one row
        seen.add(fresh.dedup_key)
        existing = store.get(fresh.dedup_key)
        if existing is None:
            store.upsert(fresh)
            result.new += 1
            continue
        existing.last_seen = now
        existing.missing_runs = 0
        existing.title = fresh.title
        existing.location_raw = fresh.location_raw
        existing.country = (
            fresh.country or existing.country
        )  # same city (same key), maybe a better country
        existing.department = fresh.department or existing.department
        existing.url = fresh.url
        existing.external_id = fresh.external_id
        existing.priority = company.priority
        existing.group = company.group
        existing.company_name = company.name
        if fresh.posted_at and not existing.posted_at:
            existing.posted_at = fresh.posted_at
        if fresh.description_snippet:
            existing.description_snippet = fresh.description_snippet
        if existing.classified_by == "rules":
            existing.employment_type = fresh.employment_type
            existing.function = fresh.function
        if existing.status == "closed":
            existing.status = "open"
            existing.reopened += 1
            result.reopened += 1
        store.upsert(existing)
    result.seen += len(seen)
    return seen


def scope_fingerprint(profile: dict) -> str:
    """Changes whenever the profile could change what is in scope."""
    parts = {k: profile.get(k) for k in ("scope", "legal_rules", "employment_type_rules", "cities")}
    return hashlib.sha1(json.dumps(parts, sort_keys=True, default=str).encode()).hexdigest()


def load_fixture(company: Company) -> object:
    for cand in (
        FIXTURES / f"{company.ats}_{company.slug}.json",
        FIXTURES / f"{company.slug}.json",
        FIXTURES / f"{company.ats}.json",
    ):
        if cand.exists():
            return json.loads(cand.read_text(encoding="utf-8"))
    raise SourceError(f"no fixture for {company.slug} ({company.ats})", company=company.name)


def run(
    tier: str = "daily",
    *,
    db_path: str | Path = DEFAULT_DB,
    companies_path: str | Path = DEFAULT_COMPANIES,
    profile_path: str | Path = DEFAULT_PROFILE,
    docs_dir: str | Path = DEFAULT_DOCS,
    dry_run: bool = False,
    only: list[str] | None = None,
    use_llm: bool = True,
    render: bool = True,
    now: datetime | None = None,
    workers: int = DEFAULT_WORKERS,
) -> RunResult:
    now = now or now_utc()
    profile = load_profile(profile_path)
    companies = load_registry(companies_path)
    selected = select_companies(companies, tier=tier, today_is_monday=now.weekday() == 0)
    if only:
        wanted = {s.strip() for s in only}
        selected = [c for c in selected if c.slug in wanted or c.name in wanted]
    classifier = RuleClassifier(profile)
    scorer = Scorer(profile)
    prefer_cities = set(profile.get("cities") or {})
    store = Store(db_path)
    scope = profile.get("scope") or {}
    # Pages rejected under an older profile may be in scope now: forget them and read them again.
    fingerprint = scope_fingerprint(profile)
    if store.meta_get("scope_fingerprint") != fingerprint:
        store.clear_skipped()
        store.meta_put("scope_fingerprint", fingerprint)
    result = RunResult()
    result.run_id = store.start_run(tier, dry_run=dry_run)
    result.sources_total = len(selected)
    log.info(
        "run #%d tier=%s companies=%d workers=%d dry_run=%s",
        result.run_id,
        tier,
        len(selected),
        workers,
        dry_run,
    )

    def known_for(company: Company) -> dict[str, RawPosting]:
        return {
            o.url: RawPosting(
                external_id=o.external_id,
                title=o.title,
                location_raw=o.location_raw,
                department=o.department,
                posted_at=o.posted_at,
                url=o.url,
                description_snippet=o.description_snippet,
                employment_type_raw=o.employment_type_raw,
            )
            for o in store.openings_for_company(company.slug)
            if o.status == "open"  # closed rows are re-read like new ones if they come back
        }

    def fetch_one(
        company: Company, known: dict[str, RawPosting], skipped: set[str]
    ) -> tuple[list[RawPosting], set[str]]:
        """Runs in a worker thread: network only, no database access.

        Returns the postings and the previously skipped URLs the source still lists."""
        adapter = get_adapter(company)
        adapter.known_postings = known
        adapter.skipped_urls = skipped

        def relevant(raw: RawPosting) -> bool:
            if not raw.title:
                return False
            return in_scope(build_opening(company, raw, classifier, now, 0, prefer_cities), scope)

        adapter.relevant = relevant
        postings = adapter.parse(load_fixture(company)) if dry_run else adapter.fetch()
        return postings, set(getattr(adapter, "live_skipped", ()) or ())

    def apply(
        company: Company, outcome: tuple[list[RawPosting], set[str]] | BaseException
    ) -> None:
        """Runs on the main thread: all SQLite writes happen here, one source at a time."""
        if isinstance(outcome, SourceError):
            log.warning("%s: %s", company.name, outcome)
            store.record_source_error(
                company.slug, company.name, company.ats, result.run_id, str(outcome)
            )
            result.errors[company.slug] = str(outcome)
            return
        if isinstance(outcome, BaseException):  # any adapter bug must not abort the run
            log.error("%s: unexpected error: %s", company.name, outcome, exc_info=outcome)
            msg = f"{type(outcome).__name__}: {outcome}"
            store.record_source_error(company.slug, company.name, company.ats, result.run_id, msg)
            result.errors[company.slug] = msg
            return
        postings, still_skipped = outcome
        dropped: set[str] = set()
        seen = merge_into_store(
            store,
            company,
            postings,
            classifier,
            now,
            result.run_id,
            result,
            scope,
            prefer_cities,
            dropped,
        )
        result.closed += store.mark_missing(company.slug, seen, result.run_id)
        store.commit()
        if company.ats == "sitemap":
            store.replace_skipped(company.slug, still_skipped | dropped)
        store.record_source_success(
            company.slug, company.name, company.ats, result.run_id, len(seen)
        )
        result.sources_ok += 1
        log.info(
            "%s: %d kept of %d read (%s)",
            company.name,
            len(seen),
            len(postings) + len(still_skipped),
            company.ats,
        )

    # Sitemap-style sources need to know what is already stored before they fetch; read that on
    # the main thread, then fan the network work out to `workers` threads (one employer each,
    # still one request per second per host) and apply results here as they complete.
    known_by_slug = {
        c.slug: (known_for(c) if c.ats in ("sitemap", "workday") else {}) for c in selected
    }
    skipped_by_slug = {
        c.slug: (store.skipped_urls(c.slug) if c.ats == "sitemap" else set()) for c in selected
    }
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        futures = {
            pool.submit(fetch_one, c, known_by_slug[c.slug], skipped_by_slug[c.slug]): c
            for c in selected
        }
        for fut in as_completed(futures):
            company = futures[fut]
            try:
                apply(company, fut.result())
            except BaseException as e:  # noqa: BLE001
                apply(company, e)

    # Optional LLM pass for legal rows the rules left without a level or a practice area.
    all_openings = store.all_openings()
    if use_llm and not dry_run and llm_available():
        n = llm_classify([o for o in all_openings if o.status == "open"], store)
        log.info("LLM classified %d openings", n)

    # Re-score everything (recency decays, profile may have changed).
    for o in all_openings:
        o.score_breakdown = scorer.score(o, now=now)
        o.fit_score = o.score_breakdown.total
        store.upsert(o)
    store.commit()

    store.finish_run(
        result.run_id,
        sources_total=result.sources_total,
        sources_ok=result.sources_ok,
        openings_seen=result.seen,
        openings_new=result.new,
    )
    if render:
        render_pages(store, profile, docs_dir)
    store.close()
    log.info(
        "done: %d/%d sources ok, %d seen, %d new, %d closed, %d reopened, %d out of scope",
        result.sources_ok,
        result.sources_total,
        result.seen,
        result.new,
        result.closed,
        result.reopened,
        result.skipped,
    )
    return result


def rescore(
    *,
    db_path: str | Path = DEFAULT_DB,
    profile_path: str | Path = DEFAULT_PROFILE,
    docs_dir: str | Path = DEFAULT_DOCS,
    render: bool = True,
    now: datetime | None = None,
) -> int:
    """Apply the current profile.yaml to the stored openings without scanning anything.

    Rows classified by the rules get their level and practice area again; every row gets a
    new fit score, and rows the scope no longer keeps (no longer a legal role, say) are
    removed. Returns the number of rows whose level or practice area changed."""
    now = now or now_utc()
    profile = load_profile(profile_path)
    classifier = RuleClassifier(profile)
    scorer = Scorer(profile)
    store = Store(db_path)
    scope = profile.get("scope") or {}
    changed = 0
    for o in store.all_openings():
        if o.classified_by == "rules":
            et, fn = classifier.classify(
                o.title,
                o.department,
                o.description_snippet,
                o.employment_type_raw,
                law_firm=o.group == "law_firm",
            )
            if (et, fn) != (o.employment_type, o.function):
                changed += 1
                o.employment_type, o.function = et, fn  # type: ignore[assignment]
        if not in_scope(o, scope):
            store.delete(o.dedup_key)
            continue
        o.score_breakdown = scorer.score(o, now=now)
        o.fit_score = o.score_breakdown.total
        store.upsert(o)
    store.commit()
    if render:
        render_pages(store, profile, docs_dir)
    store.close()
    return changed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="radar", description="Legal Radar Scanner")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run", help="scan sources, update the database and render the pages")
    p.add_argument("--tier", choices=["daily", "all"], default="daily")
    p.add_argument("--all", action="store_true", help="shortcut for --tier all")
    p.add_argument(
        "--dry-run", action="store_true", help="use recorded fixtures instead of live sites"
    )
    p.add_argument("--only", help="comma-separated company slugs/names to scan")
    p.add_argument("--db", default=str(DEFAULT_DB))
    p.add_argument("--companies", default=str(DEFAULT_COMPANIES))
    p.add_argument("--profile", default=str(DEFAULT_PROFILE))
    p.add_argument("--docs", default=str(DEFAULT_DOCS))
    p.add_argument(
        "--workers",
        type=int,
        default=DEFAULT_WORKERS,
        help="employers fetched concurrently (1 = sequential)",
    )
    p.add_argument("--no-llm", action="store_true")
    p.add_argument("--no-render", action="store_true")
    p.add_argument("-v", "--verbose", action="store_true")
    r = sub.add_parser("render", help="re-render the pages from the database without scanning")
    r.add_argument("--db", default=str(DEFAULT_DB))
    r.add_argument("--profile", default=str(DEFAULT_PROFILE))
    r.add_argument("--docs", default=str(DEFAULT_DOCS))
    s = sub.add_parser(
        "rescore", help="apply profile.yaml to the stored openings (level, area, fit) and render"
    )
    s.add_argument("--db", default=str(DEFAULT_DB))
    s.add_argument("--profile", default=str(DEFAULT_PROFILE))
    s.add_argument("--docs", default=str(DEFAULT_DOCS))
    d = sub.add_parser("digest", help="write the morning digest (new since last run, by fit)")
    d.add_argument("--db", default=str(DEFAULT_DB))
    d.add_argument("--profile", default=str(DEFAULT_PROFILE))
    d.add_argument("--site-url", default="https://albertsimonato-coder.github.io/tracker_legal/")
    d.add_argument("--html", required=True, help="where to write the HTML body")
    d.add_argument("--text", required=True, help="where to write the plain-text body")
    d.add_argument("--subject", required=True, help="where to write the subject line")
    d.add_argument("--markdown", help="where to write a Markdown body (for a GitHub issue)")
    d.add_argument(
        "--always",
        action="store_true",
        help="test mode: fall back to the N-day window and always exit 0",
    )
    c = sub.add_parser("check", help="validate companies.yaml and profile.yaml")
    c.add_argument("--companies", default=str(DEFAULT_COMPANIES))
    c.add_argument("--profile", default=str(DEFAULT_PROFILE))
    args = parser.parse_args(argv)

    logging.basicConfig(
        level=logging.DEBUG if getattr(args, "verbose", False) else logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        stream=sys.stderr,
    )
    logging.getLogger("httpx").setLevel(logging.WARNING)

    if args.cmd == "run":
        res = run(
            "all" if args.all else args.tier,
            db_path=args.db,
            companies_path=args.companies,
            profile_path=args.profile,
            docs_dir=args.docs,
            dry_run=args.dry_run,
            only=args.only.split(",") if args.only else None,
            use_llm=not args.no_llm,
            render=not args.no_render,
            workers=args.workers,
        )
        for slug, err in res.errors.items():
            print(f"SOURCE ERROR {slug}: {err}", file=sys.stderr)
        return 0
    if args.cmd == "rescore":
        n = rescore(db_path=args.db, profile_path=args.profile, docs_dir=args.docs)
        print(f"re-scored; {n} openings changed level or practice area")
        return 0
    if args.cmd == "render":
        store = Store(args.db)
        render_pages(store, load_profile(args.profile), args.docs)
        store.close()
        return 0
    if args.cmd == "digest":
        from radar.digest import build_digest

        store = Store(args.db)
        subject, html_body, text_body, n = build_digest(
            store, load_profile(args.profile), args.site_url, always=args.always
        )
        store.close()
        Path(args.html).write_text(html_body, encoding="utf-8")
        Path(args.text).write_text(text_body, encoding="utf-8")
        Path(args.subject).write_text(subject, encoding="utf-8")
        if args.markdown:
            Path(args.markdown).write_text(
                getattr(build_digest, "last_markdown", text_body), encoding="utf-8"
            )
        print(subject)
        return 0 if n else 3
    if args.cmd == "check":
        companies = load_registry(args.companies)
        load_profile(args.profile)
        active = [c for c in companies if c.active and c.ats != "manual"]
        print(f"{len(companies)} companies, {len(active)} active with an adapter")
        return 0
    return 1
