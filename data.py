# Friday 4 December 2026 — the day's world news, for data.py.
#
# RESULTS DAY: Thursday's scheduled verdicts land on Friday. The
# Rajya Sabha result, Huang's Senate concession, Clipper's flyby,
# Kim's dawn return home and Kyiv's day of mourning are Friday's
# developments of Thursday events; each card date-notes its Thu or
# Wed element, and DATE CHECK fences the earlier news off.
#
# 33 stories in all: 3 heroes, 12 pictured cards, 18 more. Twelve
# regions. Every figure below was verified on Fri 4 Dec 2026
# against the named outlet: Kim home at dawn (Reuters, Dec 4
# dateline), Rajya Sabha 177-65 (Jagran), Huang's concession (AP),
# Kyiv 4+1 dead Thu, 24 Wed, 33 in three days (AP/Reuters), El
# Nino +3.7C Dec / +3.8C Jan (WMO via Reuters), Gaza 20,000+
# tents and 4,902 families, boy of five drowned Wed (Winter
# Emergency Committee), Clipper 3,200 km at 20:14 UTC Thu
# (AP/NASA), chess 5-3 with Game 9 Fri 14:00 UTC (Chess.com),
# Bitcoin $52,872 at 00:07 UTC Fri (Finnhub), Brent near $96
# (Reuters), RBI verdict due 04:30 UTC from 5.50% with inflation
# at 6.09%, US jobs due 13:30 UTC near +90k and 4.1% (FactSet).

HEROES = [
    {
        "num": 1,
        "region": "Europe",
        "kicker": "1 · EUROPE · KYIV — WAR",
        "badge": "33 IN 3 DAYS",
        "chip": "CONFIRMED",
        "source": "AP · REUTERS",
        "scene": "mall",
        "headline": "Kyiv mourns: 33 killed in three days of strikes",
        "body": "Thu's direct hit on the Oasis mall killed 4, plus 1 elsewhere; Wed's toll rose to 24. Kyiv declares Fri a day of mourning.",
        "why": "Daytime raids, three days running.",
    },
    {
        "num": 2,
        "region": "North America",
        "kicker": "2 · N. AMERICA · WASHINGTON — TECH",
        "badge": "SMUGGLED",
        "chip": "CONFIRMED",
        "source": "AP · SENATE",
        "scene": "senate",
        "headline": "Huang concedes: Nvidia chips were smuggled",
        "body": "'Computers are being smuggled with our chips in it,' Huang told the Senate Thu — but denies Nvidia knowingly diverted any.",
        "why": "Records preserved; Lutnick faces panel 17 Dec.",
    },
    {
        "num": 3,
        "region": "World",
        "kicker": "3 · WORLD · CLIMATE",
        "badge": "+3.7C",
        "chip": "OFFICIAL",
        "source": "WMO · REUTERS",
        "scene": "elnino",
        "headline": "Strongest El Nino on record, peaking now",
        "body": "WMO: Pacific to average 3.7C above normal in Dec, 3.8C in Jan — beyond 2015-16's 2.6C. 'Off our monitoring charts.'",
        "why": "2027 set to be hotter still.",
    },
]

CARDS = [
    {
        "num": 4, "region": "East Asia", "scene": "train",
        "kicker": "4 · EAST ASIA · PYONGYANG — DIPLOMACY",
        "chip": "CONFIRMED", "source": "REUTERS · KCNA",
        "label": "HOME AT DAWN",
        "headline": "Kim Jong Un home, hails 'new higher stage'",
        "body": "Crossed home at dawn Fri after first state visit to China in 40+ years.",
    },
    {
        "num": 5, "region": "South Asia", "scene": "india",
        "kicker": "5 · SOUTH ASIA · NEW DELHI — POLITICS",
        "chip": "CONFIRMED", "source": "JAGRAN · REUTERS",
        "label": "177–65",
        "headline": "Rajya Sabha passes women's quota bills",
        "body": "177-65 for 33% women's seats + delimitation; needs 14 states' assent.",
    },
    {
        "num": 6, "region": "Middle East", "scene": "gaza",
        "kicker": "6 · MIDDLE EAST · GAZA — HUMANITARIAN",
        "chip": "REPORTED", "source": "REUTERS · CIVIL DEFENCE",
        "label": "20,000+ TENTS",
        "headline": "Storm drowns boy, 5; 20,000+ tents flooded",
        "body": "Samir, 5, drowned Wed in a rain pond; 4,902 families hit, buried Thu.",
    },
    {
        "num": 7, "region": "Space", "scene": "clipper",
        "kicker": "7 · SPACE · EARTH FLYBY — SCIENCE",
        "chip": "CONFIRMED", "source": "AP · NASA",
        "label": "3,200 KM",
        "headline": "Clipper skims Earth, bound for Jupiter",
        "body": "20:14 UTC Thu, 3,200km west of Africa; 9 instruments on. Arrives 2030.",
    },
    {
        "num": 8, "region": "Europe", "scene": "chess",
        "kicker": "8 · EUROPE · GENEVA — SPORT",
        "chip": "CONFIRMED", "source": "FIDE · CHESS.COM",
        "label": "5–3",
        "headline": "Sindarov leads 5-3; Game 9 today",
        "body": "Game 8 drawn in 41 moves Thu; champion Gukesh still winless. 14:00 UTC.",
    },
    {
        "num": 9, "region": "Africa", "scene": "sudan",
        "kicker": "9 · AFRICA · SUDAN — WAR",
        "chip": "CONFIRMED", "source": "AP · REUTERS",
        "label": "QUAD -1",
        "headline": "UAE quits Sudan peace Quad; Khartoum cheers",
        "body": "Quit Wed, fallout Fri: 8.6m displaced inside Sudan, 4.6m fled abroad.",
    },
    {
        "num": 10, "region": "South Asia", "scene": "rbi",
        "kicker": "10 · SOUTH ASIA · MUMBAI — ECONOMY",
        "chip": "FORECAST", "source": "REUTERS POLL",
        "label": "04:30 UTC",
        "headline": "RBI decides today: hike 25 or 50bp?",
        "body": "Repo 5.50%, inflation 6.09% breached ceiling. Verdict 04:30 UTC Fri.",
    },
    {
        "num": 11, "region": "North America", "scene": "jobs",
        "kicker": "11 · N. AMERICA · WASHINGTON — ECONOMY",
        "chip": "FORECAST", "source": "FACTSET · AP",
        "label": "13:30 UTC",
        "headline": "US jobs report lands today",
        "body": "~90,000 expected vs 165,000 in Oct; jobless 4.1%. Fed meets 8-9 Dec.",
    },
    {
        "num": 12, "region": "Middle East", "scene": "hormuz",
        "kicker": "12 · MIDDLE EAST · HORMUZ — ENERGY",
        "chip": "REPORTED", "source": "REUTERS",
        "label": "~$96",
        "headline": "Brent near $96 as Hormuz fears persist",
        "body": "Third straight gain on US-Iran clash reports; 10-yr yield above 5%.",
    },
    {
        "num": 13, "region": "South Asia", "scene": "nepal",
        "kicker": "13 · SOUTH ASIA · KATHMANDU — DISASTER",
        "chip": "OFFICIAL", "source": "DISASTER AUTHORITY",
        "label": "5,366 DEAD",
        "headline": "Nepal August flood toll jumps to 5,366",
        "body": "Disaster authority revises the August flood death toll sharply up.",
    },
    {
        "num": 14, "region": "Europe", "scene": "nobel",
        "kicker": "14 · EUROPE · OSLO — POLITICS",
        "chip": "REPORTED", "source": "AFP · PRESS",
        "label": "CHAIR OUSTED",
        "headline": "Norway ousts Nobel Peace Prize chair",
        "body": "Lawmakers move against the committee chief in a surprise vote.",
    },
    {
        "num": 15, "region": "South Asia", "scene": "hasina",
        "kicker": "15 · SOUTH ASIA · DHAKA — POLITICS",
        "chip": "REPORTED", "source": "PRESS",
        "label": "AROUND 16 DEC",
        "headline": "Hasina: home before or after 16 Dec",
        "body": "Ex-PM revises return plan; won't name date or route in advance.",
    },
]

# Stories 16 to 33, as (number, text, source); each names its source.
ALSO = [
    (16, "Bitcoin $52,872 Fri 00:07 UTC, -10.6% on day", "Finnhub"),
    (17, "Turkey: M5.5 quake strikes Corum province", "AFAD"),
    (18, "India: 4 tigers dead in 2 days, poisoning feared", "Press"),
    (19, "Flipkart: Rohit Bhagat CEO; Krishnamurthy exits Fri", "Walmart"),
    (20, "IIT Guwahati: 850+ job offers, 721 placed", "Institute"),
    (21, "Cricket: South Africa top World Test standings", "ICC"),
    (22, "Gagan Narang to head Indian Olympic Association", "Press"),
    (23, "Macron: firms must keep hiring the young amid AI", "AFP"),
    (24, "Billionaires pass 3,000; wealth near $20tn", "Press"),
    (25, "Fort Hood shooter execution set for 5 Dec", "Army"),
    (26, "Sri Lanka navy detains 17 Indian fishermen", "Press"),
    (27, "UN seeks $2.8bn for Horn of Africa hunger", "UN"),
    (28, "Bad Bunny tops Spotify 2026, ~20bn streams", "Spotify"),
    (29, "Japanese robot solves Rubik's Cube in 0.0810s", "Press"),
    (30, "Denmark to sign nuclear deterrence pact with France", "Press"),
    (31, "Berlin pledges more missiles to Ukraine", "Press"),
    (32, "India-US trade talks report positive progress", "Press"),
    (33, "Vijay Raghavan: Royal Society foreign secretary", "Royal Soc."),
]

# The six figures of the navy band, as (figure, caption).
NUMBERS = [
    ("33", "killed in Ukraine, 3 days"),
    ("177–65", "Rajya Sabha vote"),
    ("3.7C", "El Nino peak, December"),
    ("20,000+", "Gaza tents flooded"),
    ("$52,872", "Bitcoin, Fri 00:07 UTC"),
    ("5–3", "Sindarov leads Gukesh"),
]

TONIGHT = (
    "STILL TO COME TODAY (UTC) — 04:30 RBI rate verdict · 13:30 US jobs report · "
    "14:00 Chess Game 9: Sindarov White, Gukesh must strike · Fed meets 8–9 Dec"
)

DATE_CHECK = (
    "EARLIER NEWS, NOT 4 DEC — Oasis mall struck Thu (Fri: mourning + tolls) · Huang heard Thu · "
    "Clipper flew Thu 20:14Z · UAE quit Quad Wed · Gaza boy drowned Wed · Kim-Xi talks Tue."
)

FOOTER = (
    "All stories Fri 4 Dec 2026 unless date-noted Thu/Wed. OFFICIAL authority · CONFIRMED 2+ outlets · "
    "REPORTED one outlet · CLAIM one side · FORECAST due today. Scenes drawn, not photos."
)

# Map pins as (x, y) fractions of the map box; story 3 is global
# and story 7 is in orbit, so neither is pinned.
PINS = {
    1: (0.585, 0.24),   # Kyiv
    2: (0.265, 0.31),   # Washington
    4: (0.800, 0.30),   # Pyongyang
    5: (0.683, 0.45),   # New Delhi
    6: (0.543, 0.45),   # Gaza
    8: (0.495, 0.26),   # Geneva
    9: (0.523, 0.55),   # Sudan
    10: (0.693, 0.61),  # Mumbai
    11: (0.215, 0.39),  # Washington, jobs
    12: (0.648, 0.48),  # Hormuz
    13: (0.717, 0.38),  # Kathmandu
    14: (0.505, 0.15),  # Oslo
    15: (0.740, 0.51),  # Dhaka
}
