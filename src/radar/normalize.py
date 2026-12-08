"""Title / location / employment-type normalisation and the dedup key."""

from __future__ import annotations

import hashlib
import re
from collections.abc import Collection

# ---------------------------------------------------------------------------
# City aliases. Keys are lowercase fragments matched as whole tokens inside the
# raw location string; values are (canonical city, ISO-2 country).
# ---------------------------------------------------------------------------
CITY_ALIASES: dict[str, tuple[str, str]] = {
    # United Kingdom
    "london": ("London", "GB"),
    "londra": ("London", "GB"),
    "londres": ("London", "GB"),
    "canary wharf": ("London", "GB"),
    "greater london": ("London", "GB"),
    "edinburgh": ("Edinburgh", "GB"),
    "glasgow": ("Glasgow", "GB"),
    "birmingham": ("Birmingham", "GB"),
    "manchester": ("Manchester", "GB"),
    "belfast": ("Belfast", "GB"),
    "bournemouth": ("Bournemouth", "GB"),
    "chester": ("Chester", "GB"),
    "knutsford": ("Knutsford", "GB"),
    "northampton": ("Northampton", "GB"),
    "porto": ("Porto", "PT"),
    # Italy
    "milan": ("Milan", "IT"),
    "milano": ("Milan", "IT"),
    "mailand": ("Milan", "IT"),
    "rome": ("Rome", "IT"),
    "roma": ("Rome", "IT"),
    "turin": ("Turin", "IT"),
    "torino": ("Turin", "IT"),
    # Luxembourg
    "luxembourg": ("Luxembourg", "LU"),
    "luxemburg": ("Luxembourg", "LU"),
    "lussemburgo": ("Luxembourg", "LU"),
    "kirchberg": ("Luxembourg", "LU"),
    "esch-sur-alzette": ("Luxembourg", "LU"),
    # Switzerland
    "zurich": ("Zurich", "CH"),
    "zürich": ("Zurich", "CH"),
    "zuerich": ("Zurich", "CH"),
    "zurigo": ("Zurich", "CH"),
    "opfikon": ("Zurich", "CH"),
    "geneva": ("Geneva", "CH"),
    "genève": ("Geneva", "CH"),
    "geneve": ("Geneva", "CH"),
    "genf": ("Geneva", "CH"),
    "ginevra": ("Geneva", "CH"),
    "lugano": ("Lugano", "CH"),
    "basel": ("Basel", "CH"),
    "bern": ("Bern", "CH"),
    "baar": ("Zug", "CH"),
    "zug": ("Zug", "CH"),
    "lausanne": ("Lausanne", "CH"),
    # France
    "paris": ("Paris", "FR"),
    "parigi": ("Paris", "FR"),
    "la défense": ("Paris", "FR"),
    "la defense": ("Paris", "FR"),
    "puteaux": ("Paris", "FR"),
    "courbevoie": ("Paris", "FR"),
    "montrouge": ("Paris", "FR"),
    "nanterre": ("Paris", "FR"),
    "levallois-perret": ("Paris", "FR"),
    "issy-les-moulineaux": ("Paris", "FR"),
    "ile-de-france": ("Paris", "FR"),
    "île-de-france": ("Paris", "FR"),
    # Ireland
    "dublin": ("Dublin", "IE"),
    "dublino": ("Dublin", "IE"),
    # Other European
    "frankfurt": ("Frankfurt", "DE"),
    "frankfurt am main": ("Frankfurt", "DE"),
    "eschborn": ("Frankfurt", "DE"),
    "francoforte": ("Frankfurt", "DE"),
    "berlin": ("Berlin", "DE"),
    "munich": ("Munich", "DE"),
    "münchen": ("Munich", "DE"),
    "amsterdam": ("Amsterdam", "NL"),
    "rotterdam": ("Rotterdam", "NL"),
    "brussels": ("Brussels", "BE"),
    "bruxelles": ("Brussels", "BE"),
    "madrid": ("Madrid", "ES"),
    "lisbon": ("Lisbon", "PT"),
    "lisboa": ("Lisbon", "PT"),
    "vienna": ("Vienna", "AT"),
    "wien": ("Vienna", "AT"),
    "copenhagen": ("Copenhagen", "DK"),
    "stockholm": ("Stockholm", "SE"),
    "oslo": ("Oslo", "NO"),
    "warsaw": ("Warsaw", "PL"),
    "warszawa": ("Warsaw", "PL"),
    "krakow": ("Krakow", "PL"),
    "kraków": ("Krakow", "PL"),
    "wroclaw": ("Wroclaw", "PL"),
    "wrocław": ("Wroclaw", "PL"),
    "budapest": ("Budapest", "HU"),
    "prague": ("Prague", "CZ"),
    "praha": ("Prague", "CZ"),
    "bucharest": ("Bucharest", "RO"),
    "athens": ("Athens", "GR"),
    "sofia": ("Sofia", "BG"),
    "monaco": ("Monaco", "MC"),
    "bratislava": ("Bratislava", "SK"),
    "zagreb": ("Zagreb", "HR"),
    "ljubljana": ("Ljubljana", "SI"),
    "belgrade": ("Belgrade", "RS"),
    "beograd": ("Belgrade", "RS"),
    "sarajevo": ("Sarajevo", "BA"),
    "prag": ("Prague", "CZ"),
    "vilnius": ("Vilnius", "LT"),
    "riga": ("Riga", "LV"),
    "tallinn": ("Tallinn", "EE"),
    "helsinki": ("Helsinki", "FI"),
    "limassol": ("Limassol", "CY"),
    "nicosia": ("Nicosia", "CY"),
    "valletta": ("Valletta", "MT"),
    "istanbul": ("Istanbul", "TR"),
    "tel aviv": ("Tel Aviv", "IL"),
    "casablanca": ("Casablanca", "MA"),
    "cairo": ("Cairo", "EG"),
    "lagos": ("Lagos", "NG"),
    "nairobi": ("Nairobi", "KE"),
    "moscow": ("Moscow", "RU"),
    "kyiv": ("Kyiv", "UA"),
    "almaty": ("Almaty", "KZ"),
    "chisinau": ("Chisinau", "MD"),
    "chișinău": ("Chisinau", "MD"),
    # More UK / Italian cities, so that a posting there is recognised as *not* London or Milan,
    # and the business parks around Luxembourg city and Milan.
    "leeds": ("Leeds", "GB"),
    "bristol": ("Bristol", "GB"),
    "liverpool": ("Liverpool", "GB"),
    "cardiff": ("Cardiff", "GB"),
    "newcastle": ("Newcastle", "GB"),
    "sheffield": ("Sheffield", "GB"),
    "nottingham": ("Nottingham", "GB"),
    "reading": ("Reading", "GB"),
    "swindon": ("Swindon", "GB"),
    "southampton": ("Southampton", "GB"),
    "cambridge": ("Cambridge", "GB"),
    "oxford": ("Oxford", "GB"),
    "aberdeen": ("Aberdeen", "GB"),
    "norwich": ("Norwich", "GB"),
    "leicester": ("Leicester", "GB"),
    "milton keynes": ("Milton Keynes", "GB"),
    "brighton": ("Brighton", "GB"),
    "peterborough": ("Peterborough", "GB"),
    "ipswich": ("Ipswich", "GB"),
    "exeter": ("Exeter", "GB"),
    "watford": ("Watford", "GB"),
    "croydon": ("Croydon", "GB"),
    "gloucester": ("Gloucester", "GB"),
    "cheltenham": ("Cheltenham", "GB"),
    "stirling": ("Stirling", "GB"),
    "dundee": ("Dundee", "GB"),
    "york": ("York", "GB"),
    "harrogate": ("Harrogate", "GB"),
    "halifax": ("Halifax", "GB"),
    "wilmslow": ("Wilmslow", "GB"),
    "skipton": ("Skipton", "GB"),
    "coventry": ("Coventry", "GB"),
    "basildon": ("Basildon", "GB"),
    "chatham": ("Chatham", "GB"),
    "welwyn garden city": ("Welwyn Garden City", "GB"),
    "radbroke": ("Radbroke", "GB"),
    "bologna": ("Bologna", "IT"),
    "florence": ("Florence", "IT"),
    "naples": ("Naples", "IT"),
    "padua": ("Padua", "IT"),
    "verona": ("Verona", "IT"),
    "genoa": ("Genoa", "IT"),
    "venice": ("Venice", "IT"),
    "bari": ("Bari", "IT"),
    "palermo": ("Palermo", "IT"),
    "brescia": ("Brescia", "IT"),
    "bergamo": ("Bergamo", "IT"),
    "trieste": ("Trieste", "IT"),
    "siena": ("Siena", "IT"),
    "parma": ("Parma", "IT"),
    "modena": ("Modena", "IT"),
    "vicenza": ("Vicenza", "IT"),
    "treviso": ("Treviso", "IT"),
    "biella": ("Biella", "IT"),
    "udine": ("Udine", "IT"),
    "ancona": ("Ancona", "IT"),
    "perugia": ("Perugia", "IT"),
    "cagliari": ("Cagliari", "IT"),
    "catania": ("Catania", "IT"),
    "trento": ("Trento", "IT"),
    "bolzano": ("Bolzano", "IT"),
    "reggio emilia": ("Reggio Emilia", "IT"),
    "pavia": ("Pavia", "IT"),
    "monza": ("Monza", "IT"),
    "varese": ("Varese", "IT"),
    "como": ("Como", "IT"),
    "novara": ("Novara", "IT"),
    "mantua": ("Mantua", "IT"),
    "lecce": ("Lecce", "IT"),
    "sondrio": ("Sondrio", "IT"),
    "firenze": ("Florence", "IT"),
    "napoli": ("Naples", "IT"),
    "padova": ("Padua", "IT"),
    "genova": ("Genoa", "IT"),
    "venezia": ("Venice", "IT"),
    "mantova": ("Mantua", "IT"),
    "strassen": ("Luxembourg", "LU"),
    "bertrange": ("Luxembourg", "LU"),
    "senningerberg": ("Luxembourg", "LU"),
    "munsbach": ("Luxembourg", "LU"),
    "leudelange": ("Luxembourg", "LU"),
    "capellen": ("Luxembourg", "LU"),
    "hesperange": ("Luxembourg", "LU"),
    "howald": ("Luxembourg", "LU"),
    "findel": ("Luxembourg", "LU"),
    "contern": ("Luxembourg", "LU"),
    "windhof": ("Luxembourg", "LU"),
    "belval": ("Luxembourg", "LU"),
    "assago": ("Milan", "IT"),
    "segrate": ("Milan", "IT"),
    "sesto san giovanni": ("Milan", "IT"),
    "city of london": ("London", "GB"),
    # Americas
    "new york": ("New York", "US"),
    "nyc": ("New York", "US"),
    "chicago": ("Chicago", "US"),
    "houston": ("Houston", "US"),
    "boston": ("Boston", "US"),
    "san francisco": ("San Francisco", "US"),
    "los angeles": ("Los Angeles", "US"),
    "miami": ("Miami", "US"),
    "stamford": ("Stamford", "US"),
    "greenwich": ("Greenwich", "US"),
    "jersey city": ("Jersey City", "US"),
    "atlanta": ("Atlanta", "US"),
    "dallas": ("Dallas", "US"),
    "charlotte": ("Charlotte", "US"),
    "toronto": ("Toronto", "CA"),
    "calgary": ("Calgary", "CA"),
    "montreal": ("Montreal", "CA"),
    "sao paulo": ("Sao Paulo", "BR"),
    "são paulo": ("Sao Paulo", "BR"),
    "mexico city": ("Mexico City", "MX"),
    "buenos aires": ("Buenos Aires", "AR"),
    # APAC / Middle East
    "singapore": ("Singapore", "SG"),
    "hong kong": ("Hong Kong", "HK"),
    "tokyo": ("Tokyo", "JP"),
    "shanghai": ("Shanghai", "CN"),
    "beijing": ("Beijing", "CN"),
    "sydney": ("Sydney", "AU"),
    "melbourne": ("Melbourne", "AU"),
    "mumbai": ("Mumbai", "IN"),
    "bengaluru": ("Bengaluru", "IN"),
    "bangalore": ("Bengaluru", "IN"),
    "hyderabad": ("Hyderabad", "IN"),
    "pune": ("Pune", "IN"),
    "chennai": ("Chennai", "IN"),
    "gurugram": ("Gurugram", "IN"),
    "gurgaon": ("Gurugram", "IN"),
    "dubai": ("Dubai", "AE"),
    "abu dhabi": ("Abu Dhabi", "AE"),
    "doha": ("Doha", "QA"),
    "riyadh": ("Riyadh", "SA"),
    "seoul": ("Seoul", "KR"),
    "taipei": ("Taipei", "TW"),
    "kuala lumpur": ("Kuala Lumpur", "MY"),
    "manila": ("Manila", "PH"),
    "johannesburg": ("Johannesburg", "ZA"),
    "cape town": ("Cape Town", "ZA"),
}

COUNTRY_ALIASES: dict[str, str] = {
    "united kingdom": "GB",
    "uk": "GB",
    "gb": "GB",
    "great britain": "GB",
    "england": "GB",
    "scotland": "GB",
    "regno unito": "GB",
    "italy": "IT",
    "italia": "IT",
    "it": "IT",
    "luxembourg": "LU",
    "lu": "LU",
    "switzerland": "CH",
    "schweiz": "CH",
    "suisse": "CH",
    "svizzera": "CH",
    "ch": "CH",
    "france": "FR",
    "fr": "FR",
    "francia": "FR",
    "ireland": "IE",
    "ie": "IE",
    "irlanda": "IE",
    "germany": "DE",
    "deutschland": "DE",
    "de": "DE",
    "netherlands": "NL",
    "the netherlands": "NL",
    "nl": "NL",
    "belgium": "BE",
    "be": "BE",
    "spain": "ES",
    "es": "ES",
    "portugal": "PT",
    "austria": "AT",
    "denmark": "DK",
    "sweden": "SE",
    "norway": "NO",
    "poland": "PL",
    "hungary": "HU",
    "czech republic": "CZ",
    "czechia": "CZ",
    "romania": "RO",
    "greece": "GR",
    "united states": "US",
    "united states of america": "US",
    "usa": "US",
    "us": "US",
    "canada": "CA",
    "brazil": "BR",
    "mexico": "MX",
    "argentina": "AR",
    "singapore": "SG",
    "hong kong": "HK",
    "hong kong sar": "HK",
    "japan": "JP",
    "china": "CN",
    "australia": "AU",
    "india": "IN",
    "united arab emirates": "AE",
    "uae": "AE",
    "qatar": "QA",
    "saudi arabia": "SA",
    "south korea": "KR",
    "korea": "KR",
    "taiwan": "TW",
    "malaysia": "MY",
    "philippines": "PH",
    "south africa": "ZA",
    "slovakia": "SK",
    "sk": "SK",
    "croatia": "HR",
    "hr": "HR",
    "slovenia": "SI",
    "si": "SI",
    "serbia": "RS",
    "rs": "RS",
    "bosnia and herzegovina": "BA",
    "bosnia": "BA",
    "ba": "BA",
    "montenegro": "ME",
    "albania": "AL",
    "north macedonia": "MK",
    "kosovo": "XK",
    "moldova": "MD",
    "md": "MD",
    "lithuania": "LT",
    "latvia": "LV",
    "estonia": "EE",
    "finland": "FI",
    "iceland": "IS",
    "cyprus": "CY",
    "malta": "MT",
    "turkey": "TR",
    "türkiye": "TR",
    "israel": "IL",
    "russia": "RU",
    "ukraine": "UA",
    "kazakhstan": "KZ",
    "morocco": "MA",
    "egypt": "EG",
    "nigeria": "NG",
    "kenya": "KE",
    "ghana": "GH",
    "tunisia": "TN",
    "algeria": "DZ",
    "costa rica": "CR",
    "colombia": "CO",
    "nicaragua": "NI",
    "honduras": "HN",
    "guatemala": "GT",
    "chile": "CL",
    "peru": "PE",
    "ecuador": "EC",
    "venezuela": "VE",
    "uruguay": "UY",
    "paraguay": "PY",
    "bolivia": "BO",
    "panama": "PA",
    "dominican republic": "DO",
    "puerto rico": "PR",
    "vietnam": "VN",
    "viet nam": "VN",
    "indonesia": "ID",
    "thailand": "TH",
    "pakistan": "PK",
    "bangladesh": "BD",
    "sri lanka": "LK",
    "new zealand": "NZ",
    "cambodia": "KH",
    "laos": "LA",
    "myanmar": "MM",
    "mongolia": "MN",
    "nepal": "NP",
    "bahrain": "BH",
    "kuwait": "KW",
    "oman": "OM",
    "jordan": "JO",
    "lebanon": "LB",
    "québec": "CA",
    "quebec": "CA",
    "ontario": "CA",
    "alberta": "CA",
    "british columbia": "CA",
}

# Longest aliases first so "frankfurt am main" wins over "frankfurt", "new york" over "york".
_CITY_KEYS = sorted(CITY_ALIASES, key=len, reverse=True)
_CITY_RE = re.compile(r"(?<![a-z])(" + "|".join(re.escape(k) for k in _CITY_KEYS) + r")(?![a-z])")
_COUNTRY_KEYS = sorted(COUNTRY_ALIASES, key=len, reverse=True)
_COUNTRY_RE = re.compile(
    r"(?<![a-z])(" + "|".join(re.escape(k) for k in _COUNTRY_KEYS) + r")(?![a-z])"
)

_REMOTE_RE = re.compile(r"\b(remote|work from home|wfh|anywhere)\b", re.I)


def normalize_location(location_raw: str, prefer: Collection[str] = ()) -> tuple[str, str]:
    """Return (city, country ISO-2). Unknown -> ("", "") or ("", country) or ("Remote", "").

    A posting may list several locations ("New York; London"). The first recognised city wins,
    unless one of the `prefer` cities (the target cities of profile.yaml) is among them."""
    if not location_raw:
        return "", ""
    text = location_raw.lower().replace("_", " ")
    text = re.sub(r"\s+", " ", text).strip()
    city, country = "", ""
    found = [CITY_ALIASES[m.group(1)] for m in _CITY_RE.finditer(text)]
    if found:
        city, country = next((f for f in found if f[0] in prefer), found[0])
    # Country: first explicit mention that is not a false positive. Two-letter aliases ("IT",
    # "DE", "US") only count when they appear upper-case as their own token in the raw string,
    # so "Salaberry-de-Valleyfield" does not become Germany.
    if not country:
        raw_tokens = set(re.findall(r"[A-Za-z]+", location_raw))
        for cm in _COUNTRY_RE.finditer(text):
            key = cm.group(1)
            if len(key) == 2 and key.upper() not in raw_tokens:
                continue
            country = COUNTRY_ALIASES[key]
            break
    if not city and _REMOTE_RE.search(text):
        city = "Remote"
    return city, country


def city_from_text(text: str, prefer: Collection[str] = ()) -> tuple[str, str]:
    """A city named in free text such as a job title ("Legal consultant - Corporate - London").

    Only cities count: country words and two-letter codes are far too ambiguous in a title
    ("US Debt", "IT Contracts")."""
    found = [CITY_ALIASES[m.group(1)] for m in _CITY_RE.finditer((text or "").lower())]
    if not found:
        return "", ""
    return next((f for f in found if f[0] in prefer), found[0])


# ---------------------------------------------------------------------------
# Titles
# ---------------------------------------------------------------------------
_TITLE_JUNK = [
    re.compile(
        r"\((?:m/f/d|m/w/d|f/m/d|f/h|h/f|m/f|w/m|m/w/x|f/m/x|m/f/x|x/f/m|all genders)\)", re.I
    ),
    re.compile(r"\b(?:m/f/d|m/w/d|f/m/d|f/h|h/f|m/w/x|x/f/m)\b", re.I),
    re.compile(r"\[[^\]]*\]"),  # [anything]
    re.compile(r"\([^)]*\b(?:req|requisition|id|ref|job)\b[^)]*\)", re.I),
    re.compile(r"\b(?:req|requisition|job)\s*(?:id|no\.?|#)?\s*[:#-]?\s*[A-Z0-9-]{4,}\b", re.I),
    re.compile(r"\b[A-Z]{1,4}-?\d{4,}\b"),  # JR123456, R-0012345
    re.compile(r"\b\d{5,}\b"),  # bare numeric ids
    re.compile(r"\b(?:19|20)\d{2}(?:\s*[-/]\s*(?:19|20)?\d{2})?\b"),  # years / ranges
    re.compile(r"[–—\-–—]\s*$"),
]
_WS = re.compile(r"\s+")


def normalize_title(title: str) -> str:
    t = title or ""
    t = t.replace(" ", " ")
    for rx in _TITLE_JUNK:
        t = rx.sub(" ", t)
    t = t.lower()
    t = re.sub(r"[^\w\s/&+.,-]", " ", t)
    t = re.sub(r"\s*[-–—:|,/]+\s*$", "", t)
    t = _WS.sub(" ", t).strip(" -–—:|,")
    return t


def dedup_key(company_slug: str, title_norm: str, city: str) -> str:
    raw = f"{company_slug}|{title_norm}|{city.lower()}"
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()
