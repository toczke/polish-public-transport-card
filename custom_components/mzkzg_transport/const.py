"""Constants for Polish Transport integration."""

DOMAIN = "mzkzg_transport"  # Technical legacy domain, kept so 2.0 can auto-migrate old entries.
ENTITY_UNIQUE_PREFIX = "polish_transport"
CONFIG_ENTRY_VERSION = 2
INTEGRATION_VERSION = "2.0.6"
DEVICE_MANUFACTURER = "Polish Transport"


def provider_entity_slug(provider: str) -> str:
    """Short, stable slug used in hub entity IDs."""
    mapping = {
        "plk_rail": "plk",
        "zbiorkom_krakow": "krakow",
        "mpk_lodz": "lodz",
    }
    if provider in mapping:
        return mapping[provider]
    for prefix in ("gtfsrt_", "gtfs_", "kiedyprzyjedzie_", "time4bus_"):
        if provider.startswith(prefix):
            return provider[len(prefix):]
    return provider

# API endpoints
ZTM_GDANSK_DEPARTURES_URL = "https://ckan2.multimediagdansk.pl/departures"
ZTM_GDANSK_STOPS_URL = (
    "https://mapa.ztm.gda.pl/dataset/"
    "c24aa637-3619-4dc2-a171-a23eec8f2172/resource/"
    "4c4025f0-01bf-41f7-a39f-d156d201b82b/download/stops.json"
)

ZKM_GDYNIA_DELAYS_URL = "https://api.zdiz.gdynia.pl/pt/delays"
ZKM_GDYNIA_STOPS_URL = "https://api.zdiz.gdynia.pl/pt/stops"
ZKM_GDYNIA_ROUTES_URL = "https://api.zdiz.gdynia.pl/pt/routes"
KIEDYPRZYJEDZIE_PKS_GDANSK_URL = "https://pksgdansk.kiedyprzyjedzie.pl"
KIEDYPRZYJEDZIE_ALBATROS_URL = "https://albatros.kiedyprzyjedzie.pl"
KIEDYPRZYJEDZIE_GRYF_URL = "https://gryf.kiedyprzyjedzie.pl"
KIEDYPRZYJEDZIE_NORD_EXPRESS_URL = "https://nordexpress.kiedyprzyjedzie.pl"
KIEDYPRZYJEDZIE_PKS_GDYNIA_URL = "https://pksgdynia.kiedyprzyjedzie.pl"
KIEDYPRZYJEDZIE_MZK_MALBORK_URL = "https://malbork.kiedyprzyjedzie.pl"
KIEDYPRZYJEDZIE_PKS_SLUPSK_URL = "https://pksslupsk.kiedyprzyjedzie.pl"
KIEDYPRZYJEDZIE_MZK_STAROGARD_URL = "https://starogard.kiedyprzyjedzie.pl"
KIEDYPRZYJEDZIE_PKS_STAROGARD_URL = "https://pksstarogard.kiedyprzyjedzie.pl"
# Kept for backwards compatibility; Bytów moved to Time4BUS (issue #38).
KIEDYPRZYJEDZIE_BYTOW_URL = "https://bytow.kiedyprzyjedzie.pl"
KIEDYPRZYJEDZIE_CZLUCHOW_URL = "https://czluchow.kiedyprzyjedzie.pl"
KIEDYPRZYJEDZIE_BIELSKO_URL = "https://bielsko.kiedyprzyjedzie.pl"
KIEDYPRZYJEDZIE_CZERNICA_URL = "https://czernica.kiedyprzyjedzie.pl"
LODZ_GTFS_URL = "https://otwarte.miasto.lodz.pl/wp-content/uploads/2025/06/GTFS.zip"
TIME4BUS_API_BASE = "https://time4bus.com/t4b"
TIME4BUS_TCZEW_OPERATOR = "tczew"
TIME4BUS_BYTOW_OPERATOR = "bytow"
TIME4BUS_TCZEW_STOPS_URL = f"{TIME4BUS_API_BASE}/operators/{TIME4BUS_TCZEW_OPERATOR}/stops"
TIME4BUS_TCZEW_LIVE_DEPARTURES_URL = f"{TIME4BUS_API_BASE}/live/schedules/{TIME4BUS_TCZEW_OPERATOR}/stops"
TIME4BUS_TCZEW_SCHEDULE_DEPARTURES_URL = f"{TIME4BUS_API_BASE}/operators/{TIME4BUS_TCZEW_OPERATOR}/stops"
TIME4BUS_BYTOW_STOPS_URL = f"{TIME4BUS_API_BASE}/operators/{TIME4BUS_BYTOW_OPERATOR}/stops"
TIME4BUS_BYTOW_LIVE_DEPARTURES_URL = f"{TIME4BUS_API_BASE}/live/schedules/{TIME4BUS_BYTOW_OPERATOR}/stops"
TIME4BUS_BYTOW_SCHEDULE_DEPARTURES_URL = f"{TIME4BUS_API_BASE}/operators/{TIME4BUS_BYTOW_OPERATOR}/stops"

# Providers
PROVIDER_ZTM = "ztm_gdansk"
PROVIDER_ZKM = "zkm_gdynia"
PROVIDER_MZK = "mzk_wejherowo"
PROVIDER_PLK = "plk_rail"
PROVIDER_PKS_GDANSK = "kiedyprzyjedzie_pks_gdansk"
PROVIDER_ALBATROS = "kiedyprzyjedzie_albatros"
PROVIDER_GRYF = "kiedyprzyjedzie_gryf"
PROVIDER_NORD_EXPRESS = "kiedyprzyjedzie_nord_express"
PROVIDER_PKS_GDYNIA = "kiedyprzyjedzie_pks_gdynia"
PROVIDER_MZK_MALBORK = "kiedyprzyjedzie_mzk_malbork"
PROVIDER_PKS_SLUPSK = "kiedyprzyjedzie_pks_slupsk"
PROVIDER_MZK_STAROGARD = "kiedyprzyjedzie_mzk_starogard"
PROVIDER_PKS_STAROGARD = "kiedyprzyjedzie_pks_starogard"
PROVIDER_BIELSKO = "kiedyprzyjedzie_bielsko"
PROVIDER_BYTOW = "kiedyprzyjedzie_bytow"
PROVIDER_CZLUCHOW = "kiedyprzyjedzie_czluchow"
PROVIDER_CZERNICA = "kiedyprzyjedzie_czernica"
PROVIDER_TCZEW = "time4bus_tczew"
PROVIDER_LODZ = "mpk_lodz"
PROVIDER_POZNAN = "gtfsrt_poznan"
PROVIDER_LUBLIN = "gtfsrt_lublin"
PROVIDER_KIELCE = "gtfsrt_kielce"
PROVIDER_RADOM = "gtfsrt_radom"
PROVIDER_CZESTOCHOWA = "gtfsrt_czestochowa"
PROVIDER_ELBLAG = "gtfsrt_elblag"
PROVIDER_GORZOW = "gtfsrt_gorzow"
PROVIDER_SUWALKI = "gtfsrt_suwalki"
PROVIDER_PRZEMYSL = "gtfsrt_przemysl"
PROVIDER_RYBNIK = "gtfsrt_rybnik"
PROVIDER_KUTNO = "gtfsrt_kutno"
PROVIDER_LEGNICA = "gtfsrt_legnica"
PROVIDER_GZM = "gtfsrt_gzm"
PROVIDER_KRAKOW = "zbiorkom_krakow"
PROVIDER_TORUN = "gtfsrt_torun"
PROVIDER_SZCZECIN = "gtfsrt_szczecin"
PROVIDER_WARSZAWA = "gtfsrt_warszawa"
PROVIDER_ELK = "gtfsrt_elk"
PROVIDER_WKD = "gtfsrt_wkd"
PROVIDER_BIALYSTOK = "gtfs_bialystok"
PROVIDER_OLSZTYN = "gtfs_olsztyn"
PROVIDER_OPOLE = "gtfs_opole"
PROVIDER_RZESZOW = "gtfs_rzeszow"
PROVIDER_OSWIECIM = "gtfs_oswiecim"
PROVIDER_RADOMSKO = "gtfs_radomsko"
PROVIDER_DEBICA = "gtfs_debica"
PROVIDER_KOLOBRZEG = "gtfs_kolobrzeg"
PROVIDER_SANOK = "gtfs_sanok"
PROVIDER_OSTROLEKA = "gtfs_ostroleka"
PROVIDER_LESZNO = "gtfs_leszno"
PROVIDER_MIELEC = "gtfs_mielec"
PROVIDER_BYDGOSZCZ = "gtfs_bydgoszcz"
PROVIDER_WROCLAW = "gtfsrt_wroclaw"
PROVIDER_SWINOUJSCIE = "gtfs_swinoujscie"
PROVIDER_WALBRZYCH = "gtfs_walbrzych"
PROVIDER_TARNOW = "gtfs_tarnow"
PROVIDER_STARACHOWICE = "gtfs_starachowice"
PROVIDER_SIEDLCE = "gtfs_siedlce"
PROVIDER_PLOCK = "gtfs_plock"
PROVIDER_PILA = "gtfs_pila"
PROVIDER_KROSNO = "gtfs_krosno"
PROVIDER_KOSZALIN = "gtfs_koszalin"
PROVIDER_KONIN = "gtfs_konin"
PROVIDER_KALISZ = "gtfs_kalisz"

GTFSRT_PROVIDERS = {
    PROVIDER_POZNAN, PROVIDER_LUBLIN, PROVIDER_KIELCE,
    PROVIDER_RADOM, PROVIDER_CZESTOCHOWA, PROVIDER_ELBLAG, PROVIDER_GORZOW,
    PROVIDER_SUWALKI, PROVIDER_PRZEMYSL, PROVIDER_RYBNIK, PROVIDER_KUTNO,
    PROVIDER_LEGNICA, PROVIDER_GZM, PROVIDER_SZCZECIN, PROVIDER_WARSZAWA,
    PROVIDER_ELK, PROVIDER_WKD,
    PROVIDER_BIALYSTOK, PROVIDER_OLSZTYN, PROVIDER_OPOLE, PROVIDER_RZESZOW, PROVIDER_LESZNO, PROVIDER_TORUN,
    PROVIDER_WROCLAW, PROVIDER_LODZ, PROVIDER_KALISZ, PROVIDER_KONIN, PROVIDER_KOSZALIN, PROVIDER_KROSNO, PROVIDER_PILA, PROVIDER_PLOCK, PROVIDER_SIEDLCE, PROVIDER_STARACHOWICE, PROVIDER_TARNOW, PROVIDER_WALBRZYCH, PROVIDER_SWINOUJSCIE,
    PROVIDER_MIELEC, PROVIDER_OSWIECIM, PROVIDER_BYDGOSZCZ, PROVIDER_KOLOBRZEG, PROVIDER_OSTROLEKA, PROVIDER_RADOMSKO,
}

KIEDYPRZYJEDZIE_BASE_URLS = {
    PROVIDER_PKS_GDANSK: KIEDYPRZYJEDZIE_PKS_GDANSK_URL,
    PROVIDER_ALBATROS: KIEDYPRZYJEDZIE_ALBATROS_URL,
    PROVIDER_GRYF: KIEDYPRZYJEDZIE_GRYF_URL,
    PROVIDER_NORD_EXPRESS: KIEDYPRZYJEDZIE_NORD_EXPRESS_URL,
    PROVIDER_PKS_GDYNIA: KIEDYPRZYJEDZIE_PKS_GDYNIA_URL,
    PROVIDER_MZK_MALBORK: KIEDYPRZYJEDZIE_MZK_MALBORK_URL,
    PROVIDER_PKS_SLUPSK: KIEDYPRZYJEDZIE_PKS_SLUPSK_URL,
    PROVIDER_MZK_STAROGARD: KIEDYPRZYJEDZIE_MZK_STAROGARD_URL,
    PROVIDER_PKS_STAROGARD: KIEDYPRZYJEDZIE_PKS_STAROGARD_URL,
    PROVIDER_BIELSKO: KIEDYPRZYJEDZIE_BIELSKO_URL,
    PROVIDER_CZLUCHOW: KIEDYPRZYJEDZIE_CZLUCHOW_URL,
    PROVIDER_CZERNICA: KIEDYPRZYJEDZIE_CZERNICA_URL,
}

TIME4BUS_BASE_URLS = {
    PROVIDER_TCZEW: TIME4BUS_API_BASE,
    # Bytów moved from kiedyPrzyjedzie to Time4BUS (issue #38); the provider id is
    # kept so existing config entries keep working after the update.
    PROVIDER_BYTOW: TIME4BUS_API_BASE,
}

TIME4BUS_OPERATORS = {
    PROVIDER_TCZEW: TIME4BUS_TCZEW_OPERATOR,
    PROVIDER_BYTOW: TIME4BUS_BYTOW_OPERATOR,
}

KIEDYPRZYJEDZIE_PROVIDERS = set(KIEDYPRZYJEDZIE_BASE_URLS)
TIME4BUS_PROVIDERS = set(TIME4BUS_BASE_URLS)

PROVIDER_LABELS = {
    PROVIDER_ZTM: "ZTM Gda\u0144sk",
    PROVIDER_ZKM: "ZKM Gdynia",
    PROVIDER_MZK: "MZK Wejherowo",
    PROVIDER_PLK: "Polskie Linie Kolejowe (PKP, SKM, PR, IC)",
    PROVIDER_PKS_GDANSK: "PKS Gda\u0144sk Sp. z o.o.",
    PROVIDER_ALBATROS: "Albatros",
    PROVIDER_GRYF: "Przewozy Autobusowe GRYF",
    PROVIDER_NORD_EXPRESS: "Nord Express",
    PROVIDER_PKS_GDYNIA: "PKS Gdynia S.A.",
    PROVIDER_MZK_MALBORK: "Miejski Zak\u0142ad Komunikacji w Malborku",
    PROVIDER_PKS_SLUPSK: "PKS S\u0142upsk S.A.",
    PROVIDER_MZK_STAROGARD: "MZK Starogard Gda\u0144ski",
    PROVIDER_PKS_STAROGARD: "PKS Starogard Gda\u0144ski S.A.",
    PROVIDER_BIELSKO: "MZK Bielsko-Bia\u0142a",
    PROVIDER_BYTOW: "Byt\u00f3w",
    PROVIDER_CZLUCHOW: "Powiat Cz\u0142uchowski",
    PROVIDER_CZERNICA: "Gmina Czernica",
    PROVIDER_TCZEW: "Tczew",
    PROVIDER_LODZ: "MPK \u0141\u00f3d\u017a",
    PROVIDER_POZNAN: "ZTM Pozna\u0144",
    PROVIDER_KRAKOW: "ZTP Krak\u00f3w",
    PROVIDER_SZCZECIN: "ZDiTM Szczecin",
    PROVIDER_WARSZAWA: "ZTM Warszawa",
    PROVIDER_ELK: "MZK Ełk",
    PROVIDER_WKD: "WKD",
    PROVIDER_LUBLIN: "ZTM Lublin",
    PROVIDER_KIELCE: "MPK Kielce",
    PROVIDER_RADOM: "MZDiK Radom",
    PROVIDER_CZESTOCHOWA: "MPK Częstochowa",
    PROVIDER_ELBLAG: "ZKM Elbląg",
    PROVIDER_GORZOW: "MZK Gorzów Wlkp.",
    PROVIDER_SUWALKI: "PGK Suwałki",
    PROVIDER_PRZEMYSL: "MZK Przemyśl",
    PROVIDER_RYBNIK: "ZTZ Rybnik",
    PROVIDER_KUTNO: "MZK Kutno",
    PROVIDER_LEGNICA: "MPK Legnica",
    PROVIDER_GZM: "ZTM GZM (Katowice)",
    PROVIDER_BIALYSTOK: "BKM Białystok",
    PROVIDER_OLSZTYN: "ZDZiT Olsztyn",
    PROVIDER_OPOLE: "MZK Opole",
    PROVIDER_RZESZOW: "ZTM Rzeszów",
    PROVIDER_BYDGOSZCZ: "ZDMiKP Bydgoszcz",
    PROVIDER_MIELEC: "MKS Mielec",
    PROVIDER_OSWIECIM: "MZK Oświęcim",
    PROVIDER_RADOMSKO: "MPK Radomsko",
    PROVIDER_DEBICA: "MKS Dębica",
    PROVIDER_KOLOBRZEG: "KM Kołobrzeg",
    PROVIDER_SANOK: "SPGK Sanok",
    PROVIDER_OSTROLEKA: "MZK Ostrołęka",
    PROVIDER_LESZNO: "MZK Leszno",
    PROVIDER_SWINOUJSCIE: "KA Świnoujście",
    PROVIDER_WALBRZYCH: "ZKM Wałbrzych",
    PROVIDER_TARNOW: "MPK Tarnów",
    PROVIDER_STARACHOWICE: "MZK Starachowice",
    PROVIDER_SIEDLCE: "MPK Siedlce",
    PROVIDER_PLOCK: "KM Płock",
    PROVIDER_PILA: "MZK Piła",
    PROVIDER_KROSNO: "MKS Krosno",
    PROVIDER_KOSZALIN: "MZK Koszalin",
    PROVIDER_KONIN: "MZK Konin",
    PROVIDER_KALISZ: "MZK Kalisz",
    PROVIDER_WROCLAW: "MPK Wroc\u0142aw",
    PROVIDER_TORUN: "MZK Toru\u0144",
}

PROVIDER_COLORS = {
    PROVIDER_ZTM: "#DA2128",
    PROVIDER_ZKM: "#005eb8",
    PROVIDER_MZK: "#478AC9",
    PROVIDER_PLK: "#1a1a2e",
    PROVIDER_PKS_GDANSK: "#475569",
    PROVIDER_ALBATROS: "#166534",
    PROVIDER_GRYF: "#2f2f2f",
    PROVIDER_NORD_EXPRESS: "#9d174d",
    PROVIDER_PKS_GDYNIA: "#0f766e",
    PROVIDER_MZK_MALBORK: "#14532d",
    PROVIDER_PKS_SLUPSK: "#0f172a",
    PROVIDER_MZK_STAROGARD: "#7f1d1d",
    PROVIDER_PKS_STAROGARD: "#1e3a8a",
    PROVIDER_BIELSKO: "#0057b8",
    PROVIDER_BYTOW: "#155e75",
    PROVIDER_CZLUCHOW: "#991b1b",
    PROVIDER_CZERNICA: "#1e3a8a",
    PROVIDER_TCZEW: "#1d4ed8",
    PROVIDER_LODZ: "#e11d48",
    PROVIDER_POZNAN: "#15803d",
    PROVIDER_LUBLIN: "#0054a0",
    PROVIDER_KIELCE: "#006d3f",
    PROVIDER_RADOM: "#1e3a8a",
    PROVIDER_CZESTOCHOWA: "#e30613",
    PROVIDER_ELBLAG: "#003d7c",
    PROVIDER_GORZOW: "#009640",
    PROVIDER_SUWALKI: "#2e5090",
    PROVIDER_PRZEMYSL: "#1b4f8f",
    PROVIDER_RYBNIK: "#e4002b",
    PROVIDER_KUTNO: "#0072bc",
    PROVIDER_LEGNICA: "#d4213d",
    PROVIDER_GZM: "#009b3a",
    PROVIDER_KRAKOW: "#e2001a",
    PROVIDER_TORUN: "#1a5276",
    PROVIDER_SZCZECIN: "#005ca9",
    PROVIDER_WARSZAWA: "#c4161c",
    PROVIDER_ELK: "#1a5276",
    PROVIDER_WKD: "#4a235a",
    PROVIDER_BIALYSTOK: "#1e40af",
    PROVIDER_OLSZTYN: "#065f46",
    PROVIDER_OPOLE: "#7c2d12",
    PROVIDER_RZESZOW: "#4338ca",
    PROVIDER_BYDGOSZCZ: "#1e40af",
    PROVIDER_MIELEC: "#c2410c",
    PROVIDER_OSWIECIM: "#166534",
    PROVIDER_RADOMSKO: "#9d174d",
    PROVIDER_DEBICA: "#4338ca",
    PROVIDER_KOLOBRZEG: "#854d0e",
    PROVIDER_SANOK: "#155e75",
    PROVIDER_OSTROLEKA: "#475569",
    PROVIDER_LESZNO: "#0f766e",
    PROVIDER_SWINOUJSCIE: "#475569",
    PROVIDER_WALBRZYCH: "#1a5276",
    PROVIDER_TARNOW: "#854d0e",
    PROVIDER_STARACHOWICE: "#991b1b",
    PROVIDER_SIEDLCE: "#155e75",
    PROVIDER_PLOCK: "#1e3a8a",
    PROVIDER_PILA: "#9d174d",
    PROVIDER_KROSNO: "#166534",
    PROVIDER_KOSZALIN: "#4338ca",
    PROVIDER_KONIN: "#b45309",
    PROVIDER_KALISZ: "#0f766e",
    PROVIDER_WROCLAW: "#c0392b",
}

CONF_STOPS = "stops"
CONF_STOP_ID = "stop_id"
CONF_PROVIDER = "provider"
CONF_NAME = "name"
CONF_API_KEY = "api_key"
CONF_PLK_TIER = "plk_tier"
CONF_SLEEP_START = "sleep_start"
CONF_SLEEP_END = "sleep_end"
CONF_SLEEP_ENABLED = "sleep_enabled"
CONF_FALLBACK_MIN = "fallback_min"
CONF_TIMETABLE_LINES = "timetable_lines"
CONF_OFFLINE_ONLY = "offline_only"

DEFAULT_SCAN_INTERVAL = 30
DEFAULT_SLEEP_START = "00:00"
DEFAULT_SLEEP_END = "04:30"
DEFAULT_FALLBACK_MIN = 8
MAX_DEPARTURES = 100
# "+" appears in zbiorkom.live api6 ids of P+R stops (e.g. "czerwone-maki-p+r01-vrfpw")
STOP_ID_PATTERN = r"^[a-zA-Z0-9_:+-]+$"

# PLK tier → max requests per hour
PLK_TIER_LIMITS = {
    "basic": 100,
    "standard": 500,
    "premium": 2000,
}

# PLK tier → max requests per day
PLK_DAILY_LIMITS = {
    "basic": 1000,
    "standard": 5000,
    "premium": 20000,
}

DELAY_THRESHOLD_SECONDS = 180  # delay binary sensor threshold (3 minutes)
MZK_GTFS_URL = "https://mkuran.pl/gtfs/wejherowo.zip"
PLK_API_BASE = "https://pdp-api.plk-sa.pl/api/v1"
