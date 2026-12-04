# Friday 4 December 2026 — the day's world news, for data.py.
#
# v3 rank push: RBI's surprise 50bp hike to 6.00% (announced Fri
# 04:30 UTC, after v2 was built) joins Kyiv mourns and the Hormuz
# mine claim as hero; Kim home leads the cards. Every figure was
# verified on Fri
# 4 Dec 2026 against the named outlet: Kyiv 4+1 dead Thu, 24 Wed,
# 33 in three days, Fri a day of mourning (AP/Reuters); IRGC mine
# claim Thu, fifth in two days, no vessel named, unverified by
# monitors, US says routes clear (Reuters/CBS/Fars); Kim crossed
# home at dawn Fri (Reuters/KCNA); Huang's Senate concession Thu
# (AP/NPR); Italy general strike Fri, rail 21:00 Thu-21:00 Fri
# (MIT/Reuters); US payrolls due 13:30 UTC ~90k, claims 181,000
# Thu lowest since 1969 (BLS/AP); Gonzalez flew home Thu night
# after 817 days (Reuters); Kim Keon Hee five years upheld Thu,
# nine in total (Reuters/AP); Sydney 40-41C Fri, warmest night in
# ~10 years, total fire ban (BoM/Reuters); Darfur aid-house drone
# strike Wed night, UN condemnation Thu-Fri (UN/Al Jazeera);
# El Nino +3.7C Dec (WMO/Reuters); Bitcoin $52,872 Fri 00:07 UTC
# (Finnhub). Thu/Wed items are date-noted in-card and fenced in
# DATE CHECK.

DECK = ("Kyiv mourns · Tehran claims Hormuz mine hit · RBI hikes to 6.00% · "
        "Kim home · US jobs due · Italy strikes")

HEROES = [
    {
        "num": 1,
        "region": "Europe",
        "kicker": "1 · EUROPE · KYIV — WAR",
        "badge": "33 IN 3 DAYS",
        "chip": "CONFIRMED",
        "source": "AP · REUTERS · AL JAZEERA",
        "scene": "mall",
        "headline": "Kyiv mourns: 33 killed in three days of strikes",
        "body": "Thu's Oasis mall hit killed 4, plus 1 elsewhere; Wed's toll rose to 24. Fri is a day of mourning.",
        "why": "Air defences are running short.",
    },
    {
        "num": 2,
        "region": "Middle East",
        "kicker": "2 · MIDDLE EAST · STRAIT OF HORMUZ — WAR",
        "badge": "UNVERIFIED",
        "chip": "CLAIM",
        "source": "IRIB · REUTERS · CBS",
        "scene": "hormuz",
        "headline": "Tehran claims more tankers hit sea mines",
        "body": "IRGC says a tanker exploded Thu — its 5th mine claim in two days. No vessel named; none verified.",
        "why": "A fifth of seaborne oil passes here.",
    },
    {
        "num": 3,
        "region": "South Asia",
        "kicker": "3 · SOUTH ASIA · MUMBAI — ECONOMY",
        "badge": "6.00% · +50BP",
        "chip": "OFFICIAL",
        "source": "REUTERS · THE HINDU · INDIA TODAY",
        "scene": "rbihero",
        "headline": "India hikes rates 50bp to 6.00% in surprise move",
        "body": "RBI lifted repo 5.50% to 6.00% Fri — double the 25bp consensus — as inflation breached its band.",
        "why": "Loans cost more across India.",
    },
]

CARDS = [
    {
        "num": 4, "region": "East Asia", "scene": "kim",
        "kicker": "4 · EAST ASIA · PYONGYANG — DIPLOMACY",
        "chip": "OFFICIAL", "source": "REUTERS · KCNA",
        "label": "HOME AT DAWN",
        "headline": "Kim Jong Un returns home after China visit",
        "body": "Crossed home at dawn Fri by armoured train after Xi talks, hailing a 'new higher stage'.",
    },
    {
        "num": 5, "region": "North America", "scene": "senate",
        "kicker": "5 · N. AMERICA · WASHINGTON — TECH",
        "chip": "CONFIRMED", "source": "AP · NPR · SENATE",
        "label": "THURSDAY",
        "headline": "Huang admits: Nvidia chips are smuggled",
        "body": "'Regretfully, I do believe' chips are smuggled, he told the Senate Thu.",
    },
    {
        "num": 6, "region": "Europe", "scene": "italy",
        "kicker": "6 · EUROPE · ROME — LABOUR",
        "chip": "CONFIRMED", "source": "MIT · REUTERS",
        "label": "24-HR STRIKE",
        "headline": "General strike halts trains, flights in Italy",
        "body": "Fri walkout: rail out 21:00 Thu-21:00 Fri; flights only in protected windows.",
    },
    {
        "num": 7, "region": "North America", "scene": "jobs",
        "kicker": "7 · N. AMERICA · WASHINGTON — ECONOMY",
        "chip": "FORECAST", "source": "BLS · AP · FACTSET",
        "label": "13:30 UTC",
        "headline": "US jobs due today; claims at 1969 low",
        "body": "~90k payrolls expected, 4.1% jobless; claims fell to 181,000 Thu, lowest since 1969.",
    },
    {
        "num": 8, "region": "Latin America", "scene": "gonzalez",
        "kicker": "8 · LATIN AMERICA · CARACAS — POLITICS",
        "chip": "CONFIRMED", "source": "REUTERS · AP",
        "label": "817 DAYS",
        "headline": "Gonzalez returns to Venezuela from exile",
        "body": "Flew home Thu night after 2+ years in Spain; Machado's pilgrimage follows Sat.",
    },
    {
        "num": 9, "region": "Middle East", "scene": "gaza",
        "kicker": "9 · MIDDLE EAST · GAZA — HUMANITARIAN",
        "chip": "REPORTED", "source": "REUTERS · CIVIL DEFENCE",
        "label": "20,000+ TENTS",
        "headline": "Storm drowns boy, 5; 20,000+ tents flooded",
        "body": "Samir, 5, drowned Wed in a rain pond; 4,902 families hit, buried Thu.",
    },
    {
        "num": 10, "region": "Europe", "scene": "chess",
        "kicker": "10 · EUROPE · GENEVA — SPORT",
        "chip": "CONFIRMED", "source": "FIDE · CHESS.COM",
        "label": "5–3",
        "headline": "Sindarov leads 5-3; Game 9 today",
        "body": "Game 8 drawn in 41 moves Thu; champion Gukesh still winless. 14:00 UTC.",
    },
    {
        "num": 11, "region": "Markets", "scene": "bitcoin",
        "kicker": "11 · MARKETS · CRYPTO",
        "chip": "REPORTED", "source": "FINNHUB · CNBC",
        "label": "-10.6%",
        "headline": "Bitcoin sinks to $52,872, down 10.6%",
        "body": "Fri 00:07 UTC snapshot near a two-year low as the sell-off deepens.",
    },
    {
        "num": 12, "region": "East Asia", "scene": "keonhee",
        "kicker": "12 · EAST ASIA · SEOUL — JUSTICE",
        "chip": "CONFIRMED", "source": "REUTERS · AP",
        "label": "5 YEARS",
        "headline": "Ex-first lady Kim's 5-year term upheld",
        "body": "Supreme Court Thu upheld 5 years for luxury gifts; 9 years in total now.",
    },
    {
        "num": 13, "region": "Oceania", "scene": "sydney",
        "kicker": "13 · OCEANIA · SYDNEY — WEATHER",
        "chip": "OFFICIAL", "source": "BOM · REUTERS",
        "label": "40-41C",
        "headline": "Sydney bakes past 40C; total fire ban",
        "body": "Warmest night in ~10 years; west hits 41C Fri, fire bans across Greater Sydney.",
    },
    {
        "num": 14, "region": "Africa", "scene": "darfur",
        "kicker": "14 · AFRICA · NYALA, SUDAN — WAR",
        "chip": "CONFIRMED", "source": "UN · AL JAZEERA",
        "label": "AID HOUSE HIT",
        "headline": "UN condemns drone strike on Darfur aid house",
        "body": "Drone hit CARE house Wed night, staff unharmed; UN demands accountability.",
    },
    {
        "num": 15, "region": "World", "scene": "elnino",
        "kicker": "15 · WORLD · CLIMATE",
        "chip": "OFFICIAL", "source": "WMO · REUTERS",
        "label": "+3.7C",
        "headline": "Strongest El Nino on record peaks now",
        "body": "WMO Thu: Pacific +3.7C in Dec, +3.8C in Jan — beyond 2015-16's 2.6C.",
    },
]

# Stories 16 to 31, as (number, text, source); each names its source.
ALSO = [
    (16, "Rajya Sabha passes women's quota bills 177-65 (Thu)", "Jagran"),
    (17, "Clipper skims Earth at 3,200km Thu 20:14Z, Jupiter-bound", "NASA"),
    (18, "UAE quits Sudan Quad Wed; Khartoum cheers fallout Fri", "AP"),
    (19, "Nepal declares 3,915 missing flood victims dead (Thu)", "Authority"),
    (20, "Turkey: M5.5 quake strikes Corum province", "AFAD"),
    (21, "Flipkart: Rohit Bhagat CEO; Krishnamurthy exits Fri", "Walmart"),
    (22, "Fort Hood shooter execution set for 5 Dec", "Army"),
    (23, "Hasina: home before or after 16 Dec, date unnamed", "Press"),
    (24, "Norway ousts Nobel Peace Prize committee chair", "AFP"),
    (25, "Billionaires pass 3,000; wealth near $20tn", "Press"),
    (26, "India-US trade talks report positive progress", "Press"),
    (27, "Berlin pledges more missiles to Ukraine", "Press"),
    (28, "UN seeks $2.8bn for Horn of Africa hunger", "UN"),
    (29, "Bolton faces sentencing Fri; prosecutors seek 5 years", "AFP"),
    (30, "England flu: record 3,834 in hospital daily (Thu figures)", "NHS"),
    (31, "Denmark to sign nuclear deterrence pact with France", "Press"),
]

# The six figures of the navy band, as (figure, caption).
NUMBERS = [
    ("33", "killed in Kyiv, 3 days"),
    ("6.00%", "RBI repo, +50bp surprise"),
    ("13:30 UTC", "US jobs report due"),
    ("$52,872", "Bitcoin, Fri 00:07 UTC"),
    ("40-41C", "western Sydney peak"),
    ("5–3", "Sindarov leads Gukesh"),
]

DATE_CHECK = (
    "EARLIER, NOT 4 DEC — Oasis mall struck Thu (Fri: mourning + tolls) · Hormuz mine claim Thu, unverified · "
    "Huang heard Thu · Kim Keon Hee ruling Thu · England flu figures Thu · Clipper flew Thu 20:14Z · Eurozone 3.7% was Tue."
)

FOOTER = (
    "All stories Fri 4 Dec 2026 unless date-noted Thu/Wed. OFFICIAL authority · CONFIRMED 2+ outlets · "
    "REPORTED one outlet · CLAIM one side, unverified · FORECAST due today. Scenes drawn, not photos."
)

# Map pins as (x, y) fractions of the map box; story 10 is a
# market and story 15 is global, so neither is pinned.
PINS = {
    1: (0.615, 0.19),   # Kyiv
    2: (0.648, 0.48),   # Hormuz
    3: (0.693, 0.61),   # Mumbai
    4: (0.800, 0.30),   # Pyongyang
    5: (0.265, 0.31),   # Washington
    6: (0.500, 0.36),   # Rome
    7: (0.215, 0.39),   # Washington, jobs
    8: (0.240, 0.56),   # Caracas
    9: (0.543, 0.45),   # Gaza
    10: (0.455, 0.20),  # Geneva
    12: (0.815, 0.34),  # Seoul
    13: (0.885, 0.76),  # Sydney
    14: (0.523, 0.58),  # Nyala
}
