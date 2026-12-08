"""The scope keeps a small share of what a source lists, so rejected postings must not cost a
request again on every run: page-per-job sources remember the URLs they rejected, and the
extra per-posting requests (exact dates) are spent only on postings that will be kept."""

from datetime import UTC, datetime
from pathlib import Path

import yaml

from radar import runner
from radar.adapters.sitemap import SitemapAdapter
from radar.adapters.workday import WorkdayAdapter
from radar.models import Company, RawPosting
from radar.store import Store
from tests.conftest import load_fixture

NOW = datetime(2026, 10, 23, tzinfo=UTC)
SG = "sitemap_societe-generale.json"


def _sg_adapter() -> SitemapAdapter:
    company = Company(
        name="SG",
        priority=1,
        group="bank",
        ats="sitemap",
        config={"job_url_pattern": r"/en/job-offers/", "sitemap_url": "x"},
        careers_url="https://x.test/",
    )
    return SitemapAdapter(company)


def test_sitemap_does_not_read_skipped_pages_again():
    fx = load_fixture(SG)
    adapter = _sg_adapter()
    adapter.skipped_urls = {fx["urls"][0], "https://gone.test/job/1"}
    ps = adapter.parse(fx)
    assert len(ps) == 2 and fx["urls"][0] not in {p.url for p in ps}
    # only the skipped URLs the source still lists are reported back
    assert adapter.live_skipped == {fx["urls"][0]}


def test_sitemap_fetch_spends_the_page_budget_on_unread_pages_only(monkeypatch):
    fx = load_fixture(SG)
    adapter = _sg_adapter()
    adapter.max_new = 1
    adapter.skipped_urls = {sorted(fx["urls"])[0]}
    monkeypatch.setattr(adapter, "job_urls", lambda: set(fx["urls"]))
    fetched: list[str] = []

    class Resp:
        status_code = 200

        def __init__(self, url):
            self.text = fx["pages"][url]

    class FakeHttp:
        def get(self, url, **kw):
            fetched.append(url)
            return Resp(url)

    monkeypatch.setattr(adapter, "_http", lambda: FakeHttp())
    ps = adapter.fetch()
    # the one page the budget allows is the first *unread* one, not the skipped one
    assert fetched == [sorted(fx["urls"])[1]] and len(ps) == 1
    assert adapter.live_skipped == {sorted(fx["urls"])[0]}


def _setup(tmp_path: Path, profile: dict) -> None:
    (tmp_path / "companies.yaml").write_text(
        yaml.safe_dump(
            [
                {
                    "name": "Société Générale",
                    "priority": 1,
                    "group": "bank",
                    "ats": "sitemap",
                    "config": {"job_url_pattern": r"/en/job-offers/", "sitemap_url": "x"},
                    "careers_url": "https://x.test/",
                }
            ],
            allow_unicode=True,
        )
    )
    (tmp_path / "profile.yaml").write_text(yaml.safe_dump(profile, allow_unicode=True))


def _run(tmp_path: Path):
    return runner.run(
        "all",
        db_path=tmp_path / "radar.sqlite",
        companies_path=tmp_path / "companies.yaml",
        profile_path=tmp_path / "profile.yaml",
        docs_dir=tmp_path / "docs",
        dry_run=True,
        use_llm=False,
        now=NOW,
    )


def test_runner_remembers_out_of_scope_pages_until_the_profile_changes(tmp_path, monkeypatch):
    profile = yaml.safe_load(runner.DEFAULT_PROFILE.read_text(encoding="utf-8"))
    _setup(tmp_path, profile)
    urls = set(load_fixture(SG)["urls"])
    parsed: list[str] = []
    real = SitemapAdapter._parse_page

    def spy(self, html, url):
        parsed.append(url)
        return real(self, html, url)

    monkeypatch.setattr(SitemapAdapter, "_parse_page", spy)

    # none of the three recorded Société Générale postings is a legal role
    r1 = _run(tmp_path)
    assert (r1.seen, r1.skipped, r1.errors) == (0, 3, {})
    assert set(parsed) == urls
    store = Store(tmp_path / "radar.sqlite")
    assert store.skipped_urls("societe-generale") == urls
    store.close()

    # second run: nothing is read again, and the memory is kept
    parsed.clear()
    r2 = _run(tmp_path)
    assert parsed == [] and r2.errors == {} and r2.sources_ok == 1
    store = Store(tmp_path / "radar.sqlite")
    assert store.skipped_urls("societe-generale") == urls
    store.close()

    # the profile now calls "inspector" a legal word: rejected pages are read again
    profile["legal_rules"]["include"].append("inspector")
    profile["scope"]["cities"].append("Paris")
    profile["scope"]["countries"].append("FR")
    _setup(tmp_path, profile)
    r3 = _run(tmp_path)
    assert set(parsed) == urls and r3.seen == 1
    store = Store(tmp_path / "radar.sqlite")
    assert len(store.skipped_urls("societe-generale")) == 2
    store.close()


def test_workday_dates_are_fetched_only_for_relevant_postings(wd_company):
    adapter = WorkdayAdapter(wd_company)
    base = f"{adapter.base}/{adapter.locale}/{adapter.site}"
    pages = [
        {
            "jobPostings": [
                {"externalPath": "/job/London/Legal-Counsel_R1", "postedOn": "Posted 30+ Days Ago"},
                {"externalPath": "/job/London/Oil-Trader_R2", "postedOn": "Posted 30+ Days Ago"},
            ]
        }
    ]
    legal_url = f"{base}/job/London/Legal-Counsel_R1"
    trader_url = f"{base}/job/London/Oil-Trader_R2"
    postings = [
        RawPosting(external_id="R1", title="Legal Counsel", url=legal_url),
        RawPosting(external_id="R2", title="Oil Trader", url=trader_url),
    ]
    asked: list[str] = []

    class FakeHttp:
        def get_json(self, url, **kw):
            asked.append(url)
            return {"jobPostingInfo": {"startDate": "2026-09-01"}}

    adapter.relevant = lambda p: "Legal" in p.title
    adapter._backfill_dates(FakeHttp(), pages, postings)
    assert len(asked) == 1 and asked[0].endswith("/job/London/Legal-Counsel_R1")
    assert postings[0].posted_at is not None and postings[1].posted_at is None

    # without a scope test every undated posting is looked up, as before
    asked.clear()
    adapter.relevant = None
    adapter._backfill_dates(FakeHttp(), pages, postings)
    assert len(asked) == 2


def test_sitemap_junk_jsonld_title_falls_back_to_the_page_title():
    html = (
        "<html><head><title>Legal Counsel - Funds | Acme</title>"
        '<script type="application/ld+json">{"@context":"https://schema.org",'
        '"@type":"JobPosting","title":"| Acme","occupationalCategory":"Legal",'
        '"jobLocation":{"@type":"Place","name":"Luxembourg"}}</script></head><body></body></html>'
    )
    company = Company(
        name="Acme",
        priority=1,
        group="corporate",
        ats="sitemap",
        config={
            "job_url_pattern": "/job/",
            "sitemap_url": "x",
            "title_strip": r" ?\| Acme$",
            "ignore_department": True,
        },
        careers_url="https://x.test/",
    )
    p = SitemapAdapter(company)._parse_page(html, "https://x.test/job/1")
    assert p is not None and p.title == "Legal Counsel - Funds"
    assert p.department == "" and p.location_raw == "Luxembourg"
