# The World on Friday — 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/vickyair1/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/vickyair1/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

Sum up 4 December's world news in one image — a broadsheet front
page for Friday 4 December 2026, results day: Thursday's verdicts
land. Three lead stories told big and in pictures (Kyiv mourns 33
killed in three days of Russian strikes, the Oasis mall hit;
Jensen Huang concedes to the Senate that Nvidia chips were
smuggled; the strongest El Niño on record peaks at +3.7C), each
with a "why it matters" line, then twelve more pictured stories —
Kim Jong Un home at dawn, the Rajya Sabha passes the women's
quota bills 177–65, a Gaza storm drowns a boy of five and floods
20,000+ tents, Europa Clipper skims Earth for Jupiter, Sindarov
leads Gukesh 5–3 with Game 9 today, the UAE quits the Sudan Quad,
the RBI and US jobs verdicts due today, Brent near $96, Nepal's
flood toll at 5,366, Norway ousts the Nobel chair, and Hasina
eyes a return around 16 December. A navy numbers band, a "still
to come today" strip, a world map pinned to the pictured
stories, and 18 further dated stories complete the page: 33
stories, 12 regions, every one sourced and dated to 4 December
(Thu/Wed items date-noted), with earlier news fenced off in the
DATE CHECK box.

Bounty: [Sum up 4 December's world news in one image](https://make.fun/c/news-image-20261204)

## The entry

- `entry.png` — the front page, 1024×1024, drawn in code (no photos, no network)
- `main.py` — the program: copies `entry.png` to `/output/entry.png` (Python 3.13, standard library only)
- `draw.py` + `data.py` — the generator: the 33 stories, the 15 drawn scenes, the map, and the layout

Run it locally: `python3 draw.py entry.png`, then
`mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`.
