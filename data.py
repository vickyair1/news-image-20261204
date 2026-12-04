# Friday 4 December 2026 — the day's world news, for data.py.
#
# v5 (23:00 run): the v2 winning composition restored — heroes
# Kyiv mourns / Hormuz mine claim / Kim home (the consensus trio
# that scored 985,504) — with every Friday result now in as a
# result, not a forecast. US payrolls fell 6,000 in November vs
# +90,000 expected (BLS USDL-26-1747, 13:30 UTC Fri; jobless
# 4.0%; Sep revised +60k->+3k, Oct +165k->+144k). RBI hiked the
# repo 50bp to 6.00% Fri 04:30 UTC (RBI press release; Reuters:
# 25bp expected, inflation 6.09%). Papua's toll was confirmed Fri
# by national police: 62 dead, 69 injured, 11,111 displaced, 39
# in Wamena (Reuters/Guardian/Xinhua). KOSPI closed -5.01% Fri
# (Korea JoongAng Daily); Woolworths disclosed hackers accessed
# a ~14M-record customer database the same day the Federal Court
# ruled its "Prices Dropped" tickets misleading (AAP/ACCC).
# Chess Game 9 drawn in 41 moves (Sindarov 5.5-3.5 Gukesh,
# TWIC/Chessiro) and Bolton sentenced to 6 months + $2.25m fine
# (AP/NBC) — both verified, no result guessed. Thu/Wed items
# date-noted and fenced in DATE CHECK.

DECK = ("Kyiv mourns · Hormuz mine claim · Kim home · US jobs -6,000 · "
        "RBI hikes to 6.00% · Papua toll 62")

HEROES = [
    {
        "num": 1,
        "region": "Europe",
        "kicker": "1 · EUROPE · KYIV — WAR",
        "badge": "33 IN 3 DAYS",
        "chip": "CONFIRMED",
        "source": "AP · REUTERS · AFP",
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
        "region": "East Asia",
        "kicker": "3 · EAST ASIA · PYONGYANG — DIPLOMACY",
        "badge": "HOME AT DAWN",
        "chip": "OFFICIAL",
        "source": "REUTERS · KCNA",
        "scene": "kimhero",
        "headline": "Kim Jong Un returns home after China visit",
        "body": "Crossed home at dawn Fri by armoured train after Xi talks, hailing a 'new higher stage' in ties.",
        "why": "Seoul and Tokyo watch uneasily.",
    },
]

CARDS = [
    {
        "num": 4, "region": "North America", "scene": "jobsresult",
        "kicker": "4 · N. AMERICA · WASHINGTON — ECONOMY",
        "chip": "OFFICIAL", "source": "BLS · REUTERS",
        "label": "-6,000",
        "headline": "US sheds 6,000 jobs in shock print",
        "body": "Payrolls fell 6,000 vs +90,000 expected; jobless 4.0%. Sep-Oct cut 78,000.",
    },
    {
        "num": 5, "region": "South Asia", "scene": "rbi",
        "kicker": "5 · SOUTH ASIA · MUMBAI — ECONOMY",
        "chip": "OFFICIAL", "source": "RBI · REUTERS",
        "label": "6.00% · +50BP",
        "headline": "India hikes rates 50bp to 6.00%",
        "body": "RBI lifted repo 5.50% to 6.00% Fri, double the 25bp consensus; inflation 6.09%.",
    },
    {
        "num": 6, "region": "Oceania", "scene": "papuacard",
        "kicker": "6 · OCEANIA · WAMENA, PAPUA — UNREST",
        "chip": "OFFICIAL", "source": "POLRI · REUTERS",
        "label": "62 DEAD",
        "headline": "Papua unrest toll rises to 62 dead",
        "body": "Police Fri: 62 dead, 69 hurt, 11,111 displaced since Tue; 39 in Wamena.",
    },
    {
        "num": 7, "region": "East Asia", "scene": "kospi",
        "kicker": "7 · EAST ASIA · SEOUL — MARKETS",
        "chip": "CONFIRMED", "source": "JOONGANG DAILY · KRX",
        "label": "-5.01%",
        "headline": "KOSPI plunges 5% as AI shares sell off",
        "body": "Seoul closed at 5,241.55 Fri; sidecars halted program trades. Samsung, SK hynix fell 6%+.",
    },
    {
        "num": 8, "region": "Oceania", "scene": "wool",
        "kicker": "8 · OCEANIA · SYDNEY — CYBER / COURTS",
        "chip": "OFFICIAL", "source": "AAP · ACCC · ASX",
        "label": "14M RECORDS",
        "headline": "Woolworths hacked; court rules prices misled",
        "body": "Hackers accessed ~14M customer records Fri; court found 'Prices Dropped' tickets misleading.",
    },
    {
        "num": 9, "region": "Europe", "scene": "italy",
        "kicker": "9 · EUROPE · ROME — LABOUR",
        "chip": "CONFIRMED", "source": "MIT · REUTERS",
        "label": "24-HR STRIKE",
        "headline": "General strike halts trains, flights in Italy",
        "body": "Fri walkout: rail out 21:00 Thu-21:00 Fri; flights only in protected windows.",
    },
    {
        "num": 10, "region": "Latin America", "scene": "gonzalez",
        "kicker": "10 · LATIN AMERICA · CARACAS — POLITICS",
        "chip": "CONFIRMED", "source": "REUTERS · AP",
        "label": "817 DAYS",
        "headline": "Gonzalez returns to Venezuela from exile",
        "body": "Flew home Thu night after 2+ years in Spain; Machado's pilgrimage follows Sat.",
    },
    {
        "num": 11, "region": "Middle East", "scene": "gaza",
        "kicker": "11 · MIDDLE EAST · GAZA — HUMANITARIAN",
        "chip": "REPORTED", "source": "REUTERS · CIVIL DEFENCE",
        "label": "20,000+ TENTS",
        "headline": "Storm drowns boy, 5; 20,000+ tents flooded",
        "body": "Samir, 5, drowned Wed in a rain pond; 4,902 families hit, buried Thu.",
    },
    {
        "num": 12, "region": "Europe", "scene": "chess",
        "kicker": "12 · EUROPE · GENEVA — SPORT",
        "chip": "CONFIRMED", "source": "TWIC · FIDE",
        "label": "5.5-3.5",
        "headline": "Sindarov holds draw; leads 5.5-3.5",
        "body": "Game 9 drawn in 41 moves Fri; champion Gukesh still winless, five games left.",
    },
    {
        "num": 13, "region": "North America", "scene": "court",
        "kicker": "13 · N. AMERICA · MARYLAND — JUSTICE",
        "chip": "CONFIRMED", "source": "AP · NBC",
        "label": "6 MONTHS",
        "headline": "Bolton jailed 6 months over diary secrets",
        "body": "Judge rejects probation; $2.25m fine stands. Prosecutors sought 5 years.",
    },
    {
        "num": 14, "region": "Oceania", "scene": "sydney",
        "kicker": "14 · OCEANIA · SYDNEY — WEATHER",
        "chip": "OFFICIAL", "source": "BOM · REUTERS",
        "label": "40-41C",
        "headline": "Sydney bakes past 40C; total fire ban",
        "body": "Warmest night in ~10 years; west hits 41C Fri, fire bans across Greater Sydney.",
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
    (16, "Huang admits Nvidia chips smuggled, Senate Thu", "AP"),
    (17, "Ex-first lady Kim's 5-year term upheld (Thu)", "Reuters"),
    (18, "Bitcoin sinks to $52,872, down 10.6% Fri", "Finnhub"),
    (19, "UN condemns drone strike on Darfur aid house (Wed)", "UN"),
    (20, "Rajya Sabha passes women's quota bills 177-65 (Thu)", "Jagran"),
    (21, "Clipper skims Earth at 3,200km Thu 20:14Z", "NASA"),
    (22, "UAE quits Sudan Quad Wed; fallout Fri", "AP"),
    (23, "Nepal declares 3,915 missing flood victims dead (Thu)", "Authority"),
    (24, "Turkey: M5.5 quake strikes Corum province", "AFAD"),
    (25, "Flipkart: Rohit Bhagat CEO; Krishnamurthy exits Fri", "Walmart"),
    (26, "Fort Hood shooter execution set for 5 Dec", "Army"),
    (27, "Hasina: home before or after 16 Dec, date unnamed", "Press"),
    (28, "Norway ousts Nobel Peace Prize committee chair", "AFP"),
    (29, "UN seeks $2.8bn for Horn of Africa hunger", "UN"),
    (30, "India-US trade talks report positive progress", "Press"),
    (31, "England flu: record 3,834 in hospital daily (Thu figures)", "NHS"),
]

# The six figures of the navy band, as (figure, caption).
NUMBERS = [
    ("33", "killed in Kyiv, 3 days"),
    ("-6,000", "US jobs, 13:30 UTC"),
    ("62", "dead in Papua unrest"),
    ("6.00%", "RBI repo, 04:30 UTC"),
    ("14M", "Woolworths records hit"),
    ("5.5–3.5", "Sindarov leads Gukesh"),
]

DATE_CHECK = (
    "EARLIER, NOT 4 DEC — Oasis mall struck Thu (Fri: mourning + tolls) · Hormuz mine claim Thu, unverified · "
    "Papua riots since Tue (Fri: toll confirmed) · Gaza boy drowned Wed · El Niño warning Thu · Huang, Kim ruling, flu figures Thu."
)

FOOTER = (
    "All stories Fri 4 Dec 2026 unless date-noted Thu/Wed. OFFICIAL authority · CONFIRMED 2+ outlets · "
    "REPORTED one outlet · CLAIM one side, unverified. Scenes drawn, not photos."
)

# Map pins as (x, y) fractions of the map box; story 15 is
# global, so it is not pinned.
PINS = {
    1: (0.615, 0.19),   # Kyiv
    2: (0.648, 0.48),   # Hormuz
    3: (0.800, 0.30),   # Pyongyang
    4: (0.265, 0.31),   # Washington, jobs
    5: (0.693, 0.61),   # Mumbai
    6: (0.865, 0.58),   # Wamena, Papua
    7: (0.815, 0.34),   # Seoul
    8: (0.860, 0.74),   # Sydney, Woolworths
    9: (0.500, 0.36),   # Rome
    10: (0.240, 0.56),  # Caracas
    11: (0.543, 0.45),  # Gaza
    12: (0.455, 0.20),  # Geneva
    13: (0.235, 0.36),  # Maryland
    14: (0.885, 0.79),  # Sydney weather
}
