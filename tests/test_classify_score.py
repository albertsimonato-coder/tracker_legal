from datetime import UTC, datetime

import pytest

from radar.classify import RuleClassifier, pqe_level
from radar.models import Opening
from radar.profile import load_profile
from radar.runner import DEFAULT_PROFILE
from radar.score import Scorer


def _opening(**kw) -> Opening:
    now = datetime(2026, 10, 23, tzinfo=UTC)
    base = dict(
        dedup_key="k",
        company_slug="x",
        company_name="X",
        group="bank",
        priority=1,
        external_id="1",
        title="t",
        title_norm="t",
        location_raw="",
        city="",
        country="",
        url="https://x",
        first_seen=now,
        last_seen=now,
        first_run_id=1,
    )
    base.update(kw)
    return Opening(**base)


@pytest.fixture(scope="module")
def c() -> RuleClassifier:
    return RuleClassifier(load_profile(DEFAULT_PROFILE))


@pytest.mark.parametrize(
    "title,department",
    [
        ("Legal Counsel", ""),
        ("Paralegal - Funds", ""),
        ("Trainee Solicitor 2028", ""),
        ("Assistant Company Secretary", ""),
        ("Corporate Associate (2-4 PQE)", "Legal"),
        ("Juriste droit des sociétés (H/F)", ""),
        ("Stage - Affari Legali e Societari", ""),
        ("Avvocato d'impresa", ""),
        ("ISDA Documentation Negotiator", ""),
        ("Legal Entity Management Paralegal", ""),
        ("Legal & Compliance - Legal Counsel", ""),
        ("Contracts Analyst", "Legal"),  # purely legal department, neutral title
    ],
)
def test_legal_roles_pass_the_gate(c, title, department):
    assert c.is_legal(title, department)
    assert c.function(title, department, "") != "non_legal"


@pytest.mark.parametrize(
    "title,department",
    [
        ("Legal Entity Controller", "Finance"),
        ("Senior Software Engineer", "Technology"),
        ("Compliance Officer", "Legal & Compliance"),  # another profession in a legal department
        ("Executive Assistant", "Legal"),
        ("Regulatory Exam Manager", "Legal and Compliance"),  # mixed department, no legal title
        ("Senior ServiceNow Developer - Legal, Compliance & Corporate Affairs", ""),
        ("Investment Counsellor", "Wealth Management"),
        ("Equity Sales Trader", ""),
        ("Risk Analyst", "Legal, Risk & Compliance"),
        ("Head of Law Enforcement Liaison", ""),
        ("Relationship Manager (open to protected categories under Italian Law 68/99)", ""),
        ("Legal & Compliance - BXMA Compliance, AVP", ""),  # department label in the title
        ("Senior Recruiter - Lateral Legal Hiring", ""),
        ("Legal Secretary", "Legal"),
        ("Legal Biller", ""),
        ("Business Development Manager - Litigation & Investigations", ""),
        ("Graduate Programme - Global Markets", ""),
    ],
)
def test_non_legal_roles_are_rejected(c, title, department):
    assert not c.is_legal(title, department)
    assert c.function(title, department, "the legal team will support you") == "non_legal"


def test_levels(c):
    def level(title, department="", snippet="", raw=""):
        return c.employment_type(title, department, snippet, raw)

    assert level("Trainee Solicitor - September 2028") == "trainee"
    assert level("Training Contract 2028") == "trainee"
    assert level("Praticante Avvocato - Corporate M&A") == "trainee"
    assert level("Avocat stagiaire - Investment Funds") == "trainee"  # not a "stagiaire" intern
    assert level("Legal Intern") == "internship"
    assert level("Stagiaire juriste") == "internship"
    assert level("Summer Vacation Scheme 2027") == "internship"
    assert level("Internal Legal Counsel") == "counsel"  # "internal" is not "intern"
    assert level("Senior Paralegal") == "paralegal"
    assert level("Legal Assistant") == "paralegal"
    assert level("Legal Executive Assistant") == "paralegal"
    assert level("Junior Legal Counsel") == "junior"
    assert level("Newly Qualified Solicitor - Corporate") == "junior"
    assert level("Legal Analyst") == "junior"
    assert level("Senior Legal Analyst") == "senior"
    assert level("Legal Counsel - Assistant Vice President") == "junior"
    assert level("Legal Counsel, Vice President") == "senior"
    assert level("Assistant General Counsel") == "senior"
    assert level("Head of Legal") == "senior"
    assert level("Legal Counsel") == "counsel"
    assert level("Corporate Associate") == "counsel"
    assert level("Company Secretary") == "counsel"
    assert level("Something Unusual") == "other"
    # fallbacks: the source's own employment type, the department, phrases in the description
    assert level("Legal", raw="Internship") == "internship"
    assert level("Legal Team Member", department="Interns") == "internship"
    assert level("Legal Team Member", snippet="a two-year training contract") == "trainee"
    # a description that mentions senior people says nothing about the role itself
    assert level("Legal Team Member", snippet="reporting to the general counsel") == "other"


def test_pqe_ranges(c):
    assert pqe_level("corporate associate (nq-2 pqe)") == "junior"
    assert pqe_level("banking lawyer, 1-3 pqe") == "junior"
    assert pqe_level("banking lawyer, 2-4 pqe") == "counsel"
    assert pqe_level("funds associate 3+ pqe") == "counsel"
    assert pqe_level("legal counsel - 4 to 6 years pqe") == "counsel"
    assert pqe_level("m&a lawyer 6+ pqe") == "senior"
    assert pqe_level("legal counsel") is None
    assert c.employment_type("Senior Associate, Corporate (5 PQE)", "", "", "") == "counsel"
    assert c.employment_type("Paralegal (1 year PQE equivalent)", "", "", "") == "paralegal"


def test_practice_areas(c):
    def area(title, department="", snippet=""):
        return c.function(title, department, snippet)

    assert area("Corporate M&A Lawyer") == "corporate_ma"
    assert area("Legal Counsel - Private Equity") == "corporate_ma"
    assert area("Juriste droit des sociétés") == "corporate_ma"
    assert area("Investment Funds Lawyer") == "funds"
    assert area("Legal Counsel, Asset Management") == "funds"
    assert area("Banking & Finance Lawyer") == "banking_finance"
    assert area("Legal Counsel - Global Markets") == "banking_finance"
    assert area("ISDA Documentation Negotiator") == "banking_finance"
    assert area("Assistant Company Secretary") == "governance"
    assert area("Corporate Governance Lawyer") == "governance"  # not corporate_ma
    assert area("Commercial Contracts Counsel") == "commercial"
    assert area("Financial Services Regulatory Lawyer") == "regulatory"
    assert area("Litigation Paralegal") == "disputes"
    assert area("Employment Lawyer") == "employment"
    assert area("Corporate Tax Lawyer") == "tax"  # the specialism wins over "corporate"
    assert area("Legal Counsel - Data Protection") == "ip_data"
    assert area("Real Estate Solicitor") == "real_estate"
    assert area("Senior Associate, Non-contentious Construction Lawyer") == "real_estate"
    assert area("Legal Counsel") == "general"
    # department, then multi-word phrases in the description
    assert area("Legal Counsel", "Investment Banking") == "banking_finance"
    assert area("Legal Counsel", "", "advising on private equity deals") == "corporate_ma"
    # single words in a description are too noisy to count
    assert area("Legal Counsel", "", "liaise with the tax and property teams") == "general"


def test_law_firm_fee_earner_titles(c):
    # "Corporate M&A Associate" is a banker at a bank and a lawyer at a law firm
    assert c.classify("Corporate M&A Associate", "", "") == ("counsel", "non_legal")
    assert c.classify("Corporate M&A Associate", "", "", law_firm=True) == (
        "counsel",
        "corporate_ma",
    )
    assert c.classify("Trainee - Banking & Finance", "", "", law_firm=True) == (
        "trainee",
        "banking_finance",
    )
    assert c.classify("Intern", "", "", law_firm=True) == ("internship", "general")
    assert c.function("Internship Luxembourg", "", "", law_firm=True) == "general"
    assert c.function("Intern", "", "") == "non_legal"  # at a bank, an intern is not a lawyer
    assert c.classify("Banking & Finance Trainees / Starting July 2027", "", "", law_firm=True) == (
        "trainee",
        "banking_finance",
    )
    # practice areas in Italian / French / German
    assert c.function("Associate - Lavoro", "", "", law_firm=True) == "employment"
    assert c.function("Associate - Finanza Strutturata", "", "", law_firm=True) == "banking_finance"
    assert c.function("Praticante - Bancario e Finanziario", "", "", law_firm=True) == (
        "banking_finance"
    )
    assert c.function("Rechtsanwalt (w/m/d) im Steuerrecht", "", "") == "tax"
    assert c.function("Juriste - Fonds d'investissement", "", "") == "funds"
    # business services at a law firm are still not legal roles
    assert c.function("Marketing Manager", "Business Development", "", law_firm=True) == "non_legal"
    assert c.function("HR Associate", "", "", law_firm=True) == "non_legal"
    assert c.function("People Business Partner, Business Services", "", "", law_firm=True) == (
        "non_legal"
    )
    assert c.function("Partner Assistenz (m/w/d)", "", "", law_firm=True) == "non_legal"
    assert c.function("Associate Director - Global eBilling Operations", "", "", law_firm=True) == (
        "non_legal"
    )


def test_classify_returns_level_and_area(c):
    assert c.classify("Junior Legal Counsel - M&A", "", "") == ("junior", "corporate_ma")
    assert c.classify("Senior Software Engineer", "", "") == ("senior", "non_legal")
    assert c.classify("Something Unusual", "", "") == ("other", "non_legal")


def test_score_prefers_target_city_level_and_area():
    s = Scorer(load_profile(DEFAULT_PROFILE))
    now = datetime(2026, 10, 23, tzinfo=UTC)
    good = _opening(
        title="Junior Legal Counsel - Corporate M&A",
        city="London",
        country="GB",
        employment_type="junior",
        function="corporate_ma",
        posted_at=now,
    )
    bad = _opening(
        title="Senior Litigation Counsel",
        city="Manchester",
        country="GB",
        employment_type="senior",
        function="disputes",
        posted_at=now,
    )
    bg, bb = s.score(good, now), s.score(bad, now)
    assert bg.total > 85
    assert bb.total < 45  # a fresh posting keeps the full recency component (15)
    assert "corporate" in bg.keyword_hits and "-senior" in bb.keyword_hits
    assert bg.city == 20 and bb.city < 10


def test_score_recency_decays():
    s = Scorer(load_profile(DEFAULT_PROFILE))
    now = datetime(2026, 10, 23, tzinfo=UTC)
    fresh = _opening(posted_at=now)
    old = _opening(posted_at=datetime(2026, 1, 1, tzinfo=UTC))
    assert s.score(fresh, now).recency > s.score(old, now).recency
