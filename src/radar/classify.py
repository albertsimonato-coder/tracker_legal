"""Rule-based classification: is it a legal role, at what level, in which practice area.

Everything is driven by keyword lists in profile.yaml:

- `legal_rules`            decides whether a posting is a legal role at all (title, then department)
- `employment_type_rules`  the level: trainee, internship, paralegal, junior, counsel, senior
- `function_rules`         the practice area: corporate / M&A, banking & finance, funds, ...

An optional Claude pass refines the rows the rules could not place.
"""

from __future__ import annotations

import json
import logging
import os
import re
from typing import Any

from radar.models import EmploymentType, Function, Opening

log = logging.getLogger(__name__)

EMPLOYMENT_TYPES = ("trainee", "internship", "paralegal", "junior", "counsel", "senior", "other")
FUNCTIONS = (
    "corporate_ma",
    "banking_finance",
    "funds",
    "governance",
    "commercial",
    "regulatory",
    "disputes",
    "employment",
    "tax",
    "ip_data",
    "real_estate",
    "general",
    "non_legal",
)
GENERAL = "general"  # a legal role whose practice area the rules could not tell
NON_LEGAL = "non_legal"


def _pattern(word: str) -> re.Pattern | None:
    """Keywords match as whole words. A trailing '*' makes it a prefix match
    (e.g. 'secretar*' matches secretary / secretarial / secretariat)."""
    w = str(word).strip().lower()
    if not w:
        return None
    prefix = w.endswith("*")
    w = w.rstrip("*")
    left = r"(?<![a-z0-9])" if w[0].isalnum() else ""
    right = "" if prefix or not w[-1].isalnum() else r"(?![a-z0-9])"
    return re.compile(left + re.escape(w) + right)


def _compile(
    rules: dict[str, list[str]], phrases_only: bool = False
) -> dict[str, list[re.Pattern]]:
    """`phrases_only` keeps the multi-word keywords: single words ("tax", "ip", "markets") are
    reliable in a title or a department name, but far too noisy in a free-text description."""
    out: dict[str, list[re.Pattern]] = {}
    for label, words in (rules or {}).items():
        pats = []
        for w in words or []:
            if phrases_only and " " not in str(w).strip():
                continue
            p = _pattern(w)
            if p:
                pats.append(p)
        out[label] = pats
    return out


# Levels that are only trusted when the title says so: a department called "General Counsel"
# or a description that mentions "the Head of Legal" says nothing about the role's own level.
TITLE_ONLY_LEVELS = {"counsel", "senior"}
# Level words that are reliable in a title but noisy in a department name.
TITLE_ONLY_WORDS = {
    "stage",
    "stagiaire",
    "vie",
    "v.i.e",
    "analyst",
    "assistant",
    "trainee",
    "junior",
    "graduate",
    "summer",
    "placement",
    "nq",
}

AVP = re.compile(r"assistant[ -]vice[ -]president")
INTERN_HINT = re.compile(r"intern|stage|stagiaire|tirocin|praktik|werkstudent")
# Post-qualification experience in a title: "2-4 PQE", "NQ - 3 years PQE", "6+ PQE", "5 yrs' PQE".
PQE = re.compile(
    r"(?<![a-z0-9])(?:(nq)|(\d{1,2}))\s*(?:\+|(?:-|–|to)\s*\d{1,2}\+?)?\s*"
    r"(?:years?|yrs?)?['’]?\s*(?:of\s+)?(?:pqe|post[- ]qualif)"
)


def pqe_level(title: str) -> str | None:
    """Level from the lower bound of a PQE range: NQ-2 junior, 3-5 counsel, 6+ senior."""
    m = PQE.search(title.lower())
    if not m:
        return None
    low = 0 if m.group(1) else int(m.group(2))
    return "junior" if low <= 2 else "counsel" if low <= 5 else "senior"


class RuleClassifier:
    def __init__(self, profile: dict):
        legal = profile.get("legal_rules", {}) or {}
        self.legal_include = [p for p in map(_pattern, legal.get("include", [])) if p]
        self.legal_exclude = [p for p in map(_pattern, legal.get("exclude", [])) if p]
        self.legal_departments = [p for p in map(_pattern, legal.get("departments", [])) if p]
        self.department_blockers = [
            p for p in map(_pattern, legal.get("department_blockers", [])) if p
        ]
        self.title_blockers = [p for p in map(_pattern, legal.get("title_blockers", [])) if p]
        self.law_firm_titles = [p for p in map(_pattern, legal.get("law_firm_titles", [])) if p]
        self.law_firm_blockers = [
            p for p in map(_pattern, legal.get("law_firm_blockers", [])) if p
        ]

        emp = profile.get("employment_type_rules", {}) or {}
        self.emp_rules = _compile(emp)
        soft = {k: v for k, v in emp.items() if k not in TITLE_ONLY_LEVELS}
        self.emp_rules_department = _compile(
            {k: [w for w in v if str(w).lower() not in TITLE_ONLY_WORDS] for k, v in soft.items()}
        )
        self.emp_rules_snippet = _compile(soft, phrases_only=True)

        fn = profile.get("function_rules", {}) or {}
        self.fn_rules = _compile(fn)
        self.fn_rules_snippet = _compile(fn, phrases_only=True)

    @staticmethod
    def _first_match(rules: dict[str, list[re.Pattern]], text: str) -> str | None:
        for label, pats in rules.items():
            for p in pats:
                if p.search(text):
                    return label
        return None

    # ---- is it a legal role? -------------------------------------------------
    def _strip_excluded(self, text: str) -> str:
        """Remove the look-alikes ("legal entity controller") before looking for legal words."""
        for p in self.legal_exclude:
            text = p.sub(" ", text)
        return text

    def is_legal(self, title: str, department: str = "", law_firm: bool = False) -> bool:
        """A role is legal when its title says so, or when it sits in a purely legal department
        ("Legal", not "Legal & Compliance") and its title does not name another profession
        (compliance, risk, audit ...). A technology title is never legal, whatever team it
        serves ("ServiceNow Developer - Legal & Compliance").

        At a law firm (`group: law_firm` in companies.yaml) fee-earner titles carry no legal
        word at all ("Corporate Associate", "Trainee"), so those count too; at a bank the same
        title is a banker and does not."""
        t = self._strip_excluded(title.lower())
        if any(p.search(t) for p in self.title_blockers):
            return False
        if any(p.search(t) for p in self.legal_include):
            return True
        if law_firm and any(p.search(t) for p in self.law_firm_titles):
            return not any(p.search(t) for p in self.law_firm_blockers)
        d = self._strip_excluded(department.lower())
        if d and any(p.search(d) for p in self.legal_departments):
            return not any(p.search(t) or p.search(d) for p in self.department_blockers)
        return False

    # ---- level -----------------------------------------------------------------
    def employment_type(self, title: str, department: str, snippet: str, emp_raw: str) -> str:
        # "Assistant Vice President" is a junior-to-mid grade, not a vice president.
        t = AVP.sub("avp", title.lower())
        # Title has priority; within the title, rule order wins (trainee before internship ...)
        m = self._first_match(self.emp_rules, t)
        # "Senior Legal Analyst", "Assistant General Counsel": the senior word wins
        if m == "junior" and self._first_match({"senior": self.emp_rules.get("senior", [])}, t):
            m = "senior"
        by_pqe = pqe_level(t)
        if by_pqe and m not in ("trainee", "internship", "paralegal"):
            return by_pqe
        if m:
            return m
        raw = (emp_raw or "").lower()
        if raw:
            if INTERN_HINT.search(raw):
                return "internship"
            if "graduate" in raw or "trainee" in raw or "early career" in raw:
                return "trainee"
        m = self._first_match(self.emp_rules_department, department.lower())
        if m:
            return m
        return self._first_match(self.emp_rules_snippet, snippet.lower()) or "other"

    # ---- practice area ---------------------------------------------------------
    def function(self, title: str, department: str, snippet: str, law_firm: bool = False) -> str:
        if not self.is_legal(title, department, law_firm):
            return NON_LEGAL
        return (
            self._first_match(self.fn_rules, title.lower())
            or self._first_match(self.fn_rules, department.lower())
            or self._first_match(self.fn_rules_snippet, snippet.lower())
            or GENERAL
        )

    def classify(
        self,
        title: str,
        department: str,
        snippet: str,
        emp_raw: str = "",
        law_firm: bool = False,
    ) -> tuple[str, str]:
        return (
            self.employment_type(title, department, snippet, emp_raw),
            self.function(title, department, snippet, law_firm),
        )


# ---------------------------------------------------------------------------
# Optional Claude pass for legal rows the rules left without a level or a practice area.
# ---------------------------------------------------------------------------
LLM_MODEL = os.environ.get("RADAR_LLM_MODEL", "claude-haiku-5-5")
_LLM_FUNCTIONS = tuple(f for f in FUNCTIONS if f != NON_LEGAL)

_SYSTEM = (
    "You classify legal job postings (law firms and in-house legal teams). Reply with a single "
    "JSON object and nothing else, with exactly two keys: employment_type (one of {}) and "
    "function (one of {}). trainee = training contract / trainee solicitor / praticante / "
    "avocat stagiaire / graduate scheme; internship = vacation scheme, stage or other "
    "internship; paralegal = paralegal, legal assistant or legal secretary; junior = qualified "
    "or entry-level, up to about 2 years PQE; counsel = mid-level lawyer, associate or legal "
    "counsel; senior = 6+ years PQE, senior counsel, head of legal, general counsel, partner. "
    "function is the practice area: corporate_ma = corporate, M&A, private equity; "
    "banking_finance = banking, finance, capital markets, derivatives; funds = investment "
    "funds and asset management; governance = company secretarial and corporate governance; "
    "commercial = commercial contracts; regulatory = financial regulation and compliance "
    "advice; disputes = litigation and investigations; ip_data = IP, technology, data "
    "protection; general = a generalist legal role."
).format(", ".join(EMPLOYMENT_TYPES), ", ".join(_LLM_FUNCTIONS))


def llm_available() -> bool:
    return bool(os.environ.get("ANTHROPIC_API_KEY"))


def _needs_llm(o: Opening) -> bool:
    return o.function != NON_LEGAL and (o.employment_type == "other" or o.function == GENERAL)


def llm_classify(openings: list[Opening], store: Any, max_calls: int = 200) -> int:
    """Refine undecided legal rows with Claude, cached by dedup_key in the store.

    Returns the number of rows updated."""
    if not llm_available():
        return 0
    try:
        import anthropic  # type: ignore
    except ImportError:
        log.warning(
            "ANTHROPIC_API_KEY set but `anthropic` package not installed; skipping LLM pass"
        )
        return 0
    client = anthropic.Anthropic()
    updated = 0
    calls = 0
    for o in openings:
        if not _needs_llm(o):
            continue
        cached = store.llm_cache_get(o.dedup_key)
        if cached is None:
            if calls >= max_calls:
                continue
            calls += 1
            prompt = (
                f"Company: {o.company_name}\nTitle: {o.title}\nDepartment: {o.department}\n"
                f"Location: {o.location_raw}\nEmployment type (raw): {o.employment_type_raw}\n"
                f"Description: {o.description_snippet[:600]}"
            )
            try:
                msg = client.messages.create(
                    model=LLM_MODEL,
                    max_tokens=100,
                    system=_SYSTEM,
                    messages=[{"role": "user", "content": prompt}],
                )
                text = "".join(getattr(b, "text", "") for b in msg.content)
                m = re.search(r"\{.*\}", text, re.S)
                cached = json.loads(m.group(0)) if m else {}
            except Exception as e:  # noqa: BLE001
                log.warning("LLM classify failed for %s: %s", o.title, e)
                continue
            store.llm_cache_put(o.dedup_key, LLM_MODEL, cached)
        et = cached.get("employment_type")
        fn = cached.get("function")
        changed = False
        if o.employment_type == "other" and et in EMPLOYMENT_TYPES and et != "other":
            o.employment_type = et  # type: ignore[assignment]
            changed = True
        if o.function == GENERAL and fn in _LLM_FUNCTIONS and fn != GENERAL:
            o.function = fn  # type: ignore[assignment]
            changed = True
        if changed:
            o.classified_by = "llm"
            updated += 1
    return updated


__all__ = ["RuleClassifier", "llm_classify", "llm_available", "EmploymentType", "Function"]
