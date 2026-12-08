import pytest

from radar.normalize import city_from_text, dedup_key, normalize_location, normalize_title


@pytest.mark.parametrize(
    "raw,city,country",
    [
        ("London, GB", "London", "GB"),
        ("United Kingdom - London", "London", "GB"),
        ("Londra", "London", "GB"),
        ("London  United Kingdom", "London", "GB"),
        ("Milano, Italia", "Milan", "IT"),
        ("Milan", "Milan", "IT"),
        ("Luxembourg", "Luxembourg", "LU"),
        ("Zürich", "Zurich", "CH"),
        ("Genève, Suisse", "Geneva", "CH"),
        ("Paris - La Défense", "Paris", "FR"),
        ("Dublin, Ireland", "Dublin", "IE"),
        ("New York, NY", "New York", "US"),
        ("Frankfurt am Main, Germany", "Frankfurt", "DE"),
        ("Remote - EMEA", "Remote", ""),
        ("3 Locations", "", ""),
        ("United Kingdom", "", "GB"),
        ("", "", ""),
    ],
)
def test_city_alias_map(raw, city, country):
    assert normalize_location(raw) == (city, country)


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("Sales & Trading Analyst (m/f/d)", "sales & trading analyst"),
        ("Graduate Programme 2027 – Markets [JR123456]", "graduate programme markets"),
        ("Junior Risk Analyst - Req ID: R-0098765", "junior risk analyst"),
        ("FX Trader 12345678", "fx trader"),
        ("  Quant   Researcher  ", "quant researcher"),
        ("Summer Analyst 2027 - London", "summer analyst - london"),
    ],
)
def test_title_normalisation(raw, expected):
    assert normalize_title(raw) == expected


def test_dedup_key_stable_and_case_insensitive_city():
    a = dedup_key("ubs", "summer analyst", "London")
    b = dedup_key("ubs", "summer analyst", "london")
    assert a == b and len(a) == 40
    assert dedup_key("ubs", "summer analyst", "Zurich") != a
    assert dedup_key("citi", "summer analyst", "London") != a


def test_two_letter_country_codes_only_when_upper_case_tokens():
    assert normalize_location("Salaberry-de-Valleyfield, Québec, Canada") == ("", "CA")
    assert normalize_location("Bratislava, SK") == ("Bratislava", "SK")
    assert normalize_location("Casablanca, Morocco") == ("Casablanca", "MA")
    assert normalize_location("Milano, it") == ("Milan", "IT")  # city alias carries the country
    assert normalize_location("de Valleyfield") == ("", "")


def test_target_city_preferred_in_multi_location_strings():
    targets = {"London", "Milan", "Luxembourg"}
    assert normalize_location("New York; London") == ("New York", "US")
    assert normalize_location("New York; London", prefer=targets) == ("London", "GB")
    multi = "Paris / Luxembourg / Frankfurt"
    assert normalize_location(multi, prefer=targets) == ("Luxembourg", "LU")
    assert normalize_location("Frankfurt, Germany", prefer=targets) == ("Frankfurt", "DE")
    # other UK / Italian cities are recognised, so they are not mistaken for an unknown city
    assert normalize_location("Leeds, United Kingdom") == ("Leeds", "GB")
    assert normalize_location("Bologna, Italia") == ("Bologna", "IT")
    assert normalize_location("Bertrange, Luxembourg") == ("Luxembourg", "LU")
    assert normalize_location("Strassen") == ("Luxembourg", "LU")


def test_city_from_title_ignores_country_words():
    targets = {"London", "Milan", "Luxembourg"}
    title = "Legal consultant (4+ PQE) - Payments - London"
    assert city_from_text(title, targets) == ("London", "GB")
    assert city_from_text("Financial Services Regulatory Associate - Singapore")[0] == "Singapore"
    assert city_from_text("Associate - Finance (US Debt)") == ("", "")
    assert city_from_text("IT Contracts Lawyer") == ("", "")
