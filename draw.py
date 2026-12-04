#!/usr/bin/env python3
"""Friday 4 December 2026 front page, drawn entirely in code.

A 1024x1024 broadsheet built to be read at thumbnail size: three
lead stories with tall drawn scenes and big number badges, twelve
more pictured stories, a navy band of the day's six key figures, a
strip of what is still due today, a pinned world map, and eighteen
further dated stories. Every story carries its source and a
confidence chip; news from earlier days is fenced off at the foot.

No network, no clock, no randomness: the same bytes every run.
Usage: python3 draw.py [output.png]
"""
import sys

from PIL import Image, ImageDraw, ImageFont

from data import ALSO, CARDS, DATE_CHECK, FOOTER, HEROES, NUMBERS, PINS, TONIGHT

PAGE_W = 1024
PAGE_H = 1024
PAPER = (250, 246, 235)
INK = (18, 18, 18)
RED = (168, 24, 44)
NAVY = (16, 34, 62)
BLUE = (30, 80, 140)
GREY = (105, 105, 105)
GOLD = (212, 175, 55)
CREAM = (246, 238, 218)
WHITE = (255, 255, 255)
GREEN = (22, 128, 74)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

CHIP_FILL = {
    "OFFICIAL": NAVY,
    "CONFIRMED": GREEN,
    "REPORTED": (196, 116, 28),
    "CLAIM": RED,
    "FORECAST": (140, 100, 16),
}


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(d, text, fnt, width):
    """Greedy word wrap to a pixel width."""
    out, cur = [], ""
    for word in text.split():
        trial = word if cur == "" else cur + " " + word
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def fit_lines(d, text, fnt, width, max_lines, tag):
    lines = wrap_text(d, text, fnt, width)
    if len(lines) > max_lines:
        raise SystemExit(f"OVERFLOW {tag}: {len(lines)}>{max_lines} '{text[:60]}'")
    return lines


def put_lines(d, lines, x, y, fnt, fill, leading):
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=fnt, fill=fill)
    return y + len(lines) * leading


def chip(d, x, y, label):
    fnt = F(SANS_B, 9)
    w = int(d.textlength(label, font=fnt)) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=CHIP_FILL[label])
    d.text((x + 6, y + 3), label, font=fnt, fill=WHITE)
    return w


def pin_number(d, x, y, num, r=12):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=WHITE, width=1)
    s = str(num)
    tw = d.textlength(s, font=F(SANS_B, 12))
    d.text((x + r - tw / 2, y + r - 7), s, font=F(SANS_B, 12), fill=WHITE)


def badge(d, x_right, y_bottom, label, big=False):
    fnt = F(SANS_B, 15 if big else 11)
    w = int(d.textlength(label, font=fnt)) + 16
    hgt = 25 if big else 19
    d.rectangle([x_right - w, y_bottom - hgt, x_right, y_bottom], fill=RED)
    d.text((x_right - w + 8, y_bottom - hgt + (5 if big else 3)), label, font=fnt, fill=WHITE)


def tag(d, x, y, label):
    fnt = F(SANS_B, 11)
    w = int(d.textlength(label, font=fnt)) + 14
    d.rectangle([x, y, x + w, y + 18], fill=NAVY)
    d.text((x + 7, y + 3), label, font=fnt, fill=WHITE)


# ------------------------------------------------------------ scenes
# Small local helpers keep each scene a short list of shapes.
def _box(d, x0, y0, x1, y1, fill, outline=None, width=1):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)


def _disc(d, cx, cy, rx, ry, fill, outline=None, width=1):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill, outline=outline, width=width)


def _flame(d, cx, base_y, tall, wide=11):
    d.polygon([(cx - wide, base_y), (cx, base_y - tall), (cx + wide, base_y)], fill=(240, 130, 40))
    d.polygon([(cx - wide // 2, base_y), (cx, base_y - tall * 3 // 5), (cx + wide // 2, base_y)], fill=(250, 200, 80))


def _flag(d, x, top, hgt, stripes, canton=None):
    """Vertical flagpole at x with horizontal stripes; optional canton."""
    d.line([x, top, x, top + hgt + 16], fill=INK, width=2)
    band = hgt // len(stripes)
    for i, col in enumerate(stripes):
        _box(d, x, top + i * band, x + 30, top + (i + 1) * band, col)
    if canton is not None:
        _box(d, x, top, x + 9, top + hgt, canton)


def sc_mall(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (40, 44, 58))
    g = y + h - 24
    mx, mw, mh = x + 66, 210, 92
    _box(d, mx, g - mh, mx + mw, g, (196, 188, 168))
    _box(d, mx - 8, g - mh - 8, mx + mw + 8, g - mh, (90, 84, 70))
    for r in range(3):
        for c in range(7):
            wx = mx + 12 + c * 28
            wy = g - mh + 12 + r * 28
            _box(d, wx, wy, wx + 20, wy + 20, (52, 54, 60) if (r + c) % 3 else (150, 176, 200))
    _flame(d, mx + 52, g - mh - 8, 30, 22)
    _flame(d, mx + 156, g - mh - 8, 22, 16)
    for i in range(4):
        _disc(d, mx + 58 + i * 30, g - mh - 36 - i * 5, 18, 8, (140, 140, 148))
    _box(d, x + 22, g - 66, x + 52, g - 36, (36, 72, 150))
    d.text((x + 29, g - 60), "M", font=F(SANS_B, 16), fill=WHITE)
    d.line([x + 37, g - 36, x + 37, g], fill=WHITE, width=3)
    dx, dy = x + 84, y + 22
    d.line([dx - 54, dy - 8, dx - 8, dy + 2], fill=(230, 90, 70), width=3)
    _disc(d, dx, dy + 1, 10, 5, WHITE)
    d.line([dx - 17, dy - 7, dx + 17, dy + 7], fill=WHITE, width=3)
    d.line([dx - 17, dy + 7, dx + 17, dy - 7], fill=WHITE, width=3)
    _box(d, x, g, x + w, y + h, (56, 56, 62))
    for i in range(6):
        cx = x + 100 + i * 34
        _box(d, cx - 4, g + 10, cx + 4, g + 20, (240, 236, 220))
        _disc(d, cx, g + 6, 2, 4, (250, 190, 70))
    tag(d, x + 8, y + h - 26, "KYIV · OASIS MALL")


def sc_senate(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (230, 220, 198))
    _box(d, x + 20, y + 22, x + w - 20, y + 52, (110, 84, 54))
    for i in range(7):
        cx = x + 61 + i * 36
        _disc(d, cx, y + 37, 9, 9, (70, 56, 44))
        _box(d, cx - 3, y + 44, cx + 3, y + 52, (52, 58, 78))
    _box(d, x + 20, y + 52, x + w - 20, y + 58, (150, 122, 84))
    _box(d, x + 108, y + 96, x + w - 108, y + 106, (150, 122, 84))
    cx = x + w // 2
    _disc(d, cx, y + 83, 11, 11, (70, 56, 44))
    d.polygon([(cx - 18, y + 108), (cx, y + 92), (cx + 18, y + 108)], fill=(52, 58, 78))
    d.line([cx + 14, y + 98, cx + 26, y + 84], fill=INK, width=2)
    _disc(d, cx + 27, y + 83, 4, 4, INK)
    gx, gy = x + w - 92, y + 66
    _box(d, gx, gy, gx + 56, gy + 56, (28, 60, 40), outline=GOLD, width=2)
    d.text((gx + 9, gy + 18), "GPU", font=F(SANS_B, 16), fill=(140, 230, 160))
    for i in range(4):
        d.line([gx + 8 + i * 14, gy - 8, gx + 8 + i * 14, gy], fill=GOLD, width=3)
        d.line([gx + 8 + i * 14, gy + 56, gx + 8 + i * 14, gy + 64], fill=GOLD, width=3)
    _box(d, x + 24, y + 78, x + 116, y + 104, None, outline=RED, width=3)
    d.text((x + 31, y + 83), "SMUGGLED", font=F(SANS_B, 13), fill=RED)
    tag(d, x + 8, y + h - 26, "SENATE BANKING · THURSDAY")


def sc_elnino(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (14, 26, 54))
    cx, cy = x + 116, y + h // 2 + 4
    for r, col in [(62, (180, 40, 40)), (48, (226, 90, 40)), (34, (240, 140, 40)), (20, (250, 200, 80))]:
        _disc(d, cx, cy, r, r * 2 // 3, col)
    d.text((cx - 26, cy - 8), "PACIFIC", font=F(SANS_B, 11), fill=WHITE)
    _disc(d, x + 38, y + 31, 20, 13, (70, 160, 90))
    _disc(d, x + 214, y + 28, 18, 12, (226, 170, 80))
    tx = x + w - 112
    d.rounded_rectangle([tx, y + 12, tx + 30, y + h - 42], radius=14, outline=WHITE, width=3)
    _box(d, tx + 7, y + 20, tx + 23, y + h - 48, (226, 60, 50))
    _disc(d, tx + 15, y + h - 29, 23, 23, (226, 60, 50), outline=WHITE, width=3)
    d.line([tx + 30, y + 22, tx + 54, y + 22], fill=WHITE, width=3)
    d.text((tx + 56, y + 13), "3.7C", font=F(SANS_B, 15), fill=WHITE)
    d.text((tx + 56, y + 32), "DEC", font=F(SANS_B, 10), fill=CREAM)
    tag(d, x + 8, y + h - 26, "EL NINO · STRONGEST SINCE 1950")


def sc_train(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (206, 226, 238))
    g = y + h - 24
    hx, hw, hh = x + w - 118, 96, 42
    _box(d, hx, g - hh, hx + hw, g, (196, 60, 48))
    d.polygon([(hx - 10, g - hh), (hx + hw + 10, g - hh), (hx + hw - 16, g - hh - 16), (hx + 16, g - hh - 16)], fill=(150, 40, 36))
    for i in range(4):
        _box(d, hx + 10 + i * 22, g - hh + 10, hx + 19 + i * 22, g - 6, (246, 220, 150))
    _flag(d, x + 16, y + 10, 16, [(206, 32, 40)])
    _disc(d, x + 23, y + 16, 3, 3, (250, 210, 60))
    ty = g + 4
    _box(d, x + 12, ty, x + w - 12, ty + 16, (38, 92, 62))
    _box(d, x + 12, ty + 6, x + w - 12, ty + 9, GOLD)
    for i in range(6):
        _box(d, x + 22 + i * 34, ty + 3, x + 40 + i * 34, ty + 12, (220, 232, 240))


def sc_hormuz(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (188, 216, 236))
    _box(d, x, y + h - 22, x + w, y + h, (38, 92, 140))
    d.polygon([(x + 18, y + h - 30), (x + w - 34, y + h - 30), (x + w - 48, y + h - 18), (x + 30, y + h - 18)], fill=(52, 58, 66))
    for i in range(4):
        _flame(d, x + 57 + i * 34, y + h - 28, 16, 9)
    _box(d, x + w - 62, y + h - 44, x + w - 34, y + h - 30, WHITE)
    _box(d, x + w - 46, y + h - 52, x + w - 34, y + h - 44, (206, 32, 40))
    mx, my = x + w - 22, y + h - 12
    _disc(d, mx, my, 6, 6, INK)
    d.line([mx - 9, my, mx + 9, my], fill=INK, width=2)
    d.line([mx, my - 9, mx, my + 9], fill=INK, width=2)


def sc_gaza(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (150, 168, 188))
    _box(d, x, y + h - 16, x + w, y + h, (70, 110, 150))
    for i in range(9):
        rx = x + 14 + i * 26
        d.line([rx, y + 6, rx - 6, y + 22], fill=(220, 232, 245), width=2)
    for tx in [x + 18, x + 84, x + 150]:
        ty = y + h - 34
        d.polygon([(tx, ty + 18), (tx + 26, ty), (tx + 52, ty + 18)], fill=(232, 226, 206))
        d.polygon([(tx + 20, ty + 18), (tx + 26, ty + 8), (tx + 32, ty + 18)], fill=(90, 80, 60))
    _box(d, x + w - 52, y + h - 40, x + w - 16, y + h - 16, (240, 240, 240))
    _box(d, x + w - 38, y + h - 36, x + w - 30, y + h - 20, (206, 32, 40))
    _box(d, x + w - 44, y + h - 30, x + w - 24, y + h - 26, (206, 32, 40))
    for i in range(4):
        d.arc([x + 10 + i * 56, y + h - 14, x + 40 + i * 56, y + h - 2], start=180, end=360, fill=(180, 210, 235), width=2)


def sc_india(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (232, 226, 206))
    g = y + h - 10
    hx, hw = x + 52, 140
    _box(d, hx, g - 30, hx + hw, g, (222, 210, 182))
    d.pieslice([hx + hw // 2 - 24, g - 52, hx + hw // 2 + 24, g - 24], start=180, end=360, fill=(170, 120, 70))
    for i in range(6):
        _box(d, hx + 12 + i * 22, g - 24, hx + 19 + i * 22, g - 4, (150, 130, 100))
    _flag(d, hx + hw + 8, g - 48, 18, [(240, 130, 40), WHITE, (22, 128, 74)])
    _disc(d, hx + hw + 23, g - 39, 3, 3, None, outline=BLUE, width=1)
    bx, by = x + 14, y + 10
    _box(d, bx, by, bx + 30, by + 30, WHITE, outline=NAVY, width=2)
    d.line([bx + 6, by + 16, bx + 12, by + 23], fill=GREEN, width=3)
    d.line([bx + 12, by + 23, bx + 24, by + 7], fill=GREEN, width=3)


def sc_clipper(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (10, 16, 36))
    ex, ey = x + 48, y + h - 27
    _disc(d, ex, ey, 24, 24, (50, 110, 190))
    _disc(d, ex - 5, ey - 1, 8, 7, (70, 160, 90))
    d.arc([x + 8, y + 4, x + w - 6, y + h - 6], start=200, end=340, fill=GOLD, width=2)
    sx, sy = x + w - 52, y + 20
    _box(d, sx - 11, sy - 4, sx + 11, sy + 4, WHITE)
    _box(d, sx - 36, sy - 3, sx - 13, sy + 3, BLUE)
    _box(d, sx + 13, sy - 3, sx + 36, sy + 3, BLUE)
    _disc(d, sx, sy - 6, 5, 5, GOLD)
    d.text((x + w - 78, y + h - 18), "2030", font=F(SANS_B, 11), fill=GOLD)


def sc_chess(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (238, 232, 214))
    bx, by, sq = x + 62, y + 8, 13
    for r in range(4):
        for c in range(8):
            _box(d, bx + c * sq, by + r * sq, bx + (c + 1) * sq, by + (r + 1) * sq,
                 (240, 238, 226) if (r + c) % 2 else (120, 90, 60))
    _box(d, bx - 3, by - 3, bx + 8 * sq + 3, by + 4 * sq + 3, None, outline=INK, width=2)
    kx, ky = x + 22, y + 14
    d.polygon([(kx, ky + 30), (kx + 22, ky + 30), (kx + 18, ky + 12), (kx + 26, ky + 2), (kx + 12, ky), (kx + 4, ky + 12)], fill=(30, 30, 34))
    wx = x + w - 42
    _box(d, wx, ky + 22, wx + 20, ky + 30, WHITE, outline=INK)
    d.polygon([(wx + 2, ky + 22), (wx + 10, ky + 4), (wx + 18, ky + 22)], fill=WHITE, outline=INK)
    d.line([wx + 10, ky - 2, wx + 10, ky + 6], fill=INK, width=2)
    d.line([wx + 6, ky + 2, wx + 14, ky + 2], fill=INK, width=2)


def sc_sudan(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (232, 214, 178))
    g = y + h - 12
    _box(d, x, g, x + w, y + h, (190, 150, 96))
    _box(d, x + 66, g - 26, x + 176, g - 18, (120, 90, 52))
    for cx in [x + 74, x + 104, x + 134]:
        _box(d, cx, g - 18, cx + 8, g, (90, 66, 38))
        _disc(d, cx + 4, g - 26, 6, 6, (70, 56, 44))
    tx = x + 196
    d.line([tx, g, tx + 20, g - 14], fill=(90, 66, 38), width=3)
    d.line([tx + 20, g - 14, tx + 20, g - 26], fill=(90, 66, 38), width=3)
    d.line([tx, g, tx + 20, g - 2], fill=(90, 66, 38), width=3)
    _flag(d, x + w - 44, y + 8, 21, [(22, 128, 74), WHITE, INK], canton=(206, 32, 40))


def sc_rbi(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (226, 232, 238))
    g = y + h - 10
    hx, hw = x + 56, 132
    _box(d, hx, g - 30, hx + hw, g, (238, 240, 242))
    d.polygon([(hx - 8, g - 30), (hx + hw + 8, g - 30), (hx + hw // 2, g - 46)], fill=(150, 160, 175))
    for i in range(5):
        _box(d, hx + 14 + i * 24, g - 24, hx + 22 + i * 24, g - 4, (120, 140, 168))
    d.text((hx + 34, g - 44), "RBI", font=F(SANS_B, 11), fill=NAVY)
    d.text((x + w - 52, y + 8), "%", font=F(SERIF_B, 30), fill=RED)
    _disc(d, x + 30, y + 28, 16, 16, GOLD, outline=(160, 130, 40), width=2)
    d.text((x + 24, y + 19), "Rs", font=F(SANS_B, 13), fill=(90, 66, 20))


def sc_jobs(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (238, 240, 242))
    g = y + h - 12
    d.line([x + 24, g, x + w - 16, g], fill=INK, width=2)
    _box(d, x + 52, g - 42, x + 84, g, BLUE)
    d.text((x + 56, g - 56), "165k", font=F(SANS_B, 10), fill=NAVY)
    d.text((x + 58, g + 2), "OCT", font=F(SANS_B, 8), fill=GREY)
    for yy in range(g - 24, g, 6):
        d.line([x + 118, yy, x + 150, yy], fill=(196, 116, 28), width=3)
    _box(d, x + 118, g - 26, x + 150, g, None, outline=(196, 116, 28), width=2)
    d.text((x + 116, g - 40), "~90k?", font=F(SANS_B, 10), fill=(196, 116, 28))
    d.text((x + 124, g + 2), "NOV", font=F(SANS_B, 8), fill=GREY)
    d.text((x + w - 74, y + 8), "4.1%", font=F(SERIF_B, 20), fill=RED)


def sc_nepal(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (170, 190, 210))
    _box(d, x, y + h - 20, x + w, y + h, (70, 110, 150))
    for hx in [x + 26, x + 104, x + 182]:
        _box(d, hx, y + h - 38, hx + 56, y + h - 14, (222, 210, 182))
        d.polygon([(hx - 6, y + h - 38), (hx + 62, y + h - 38), (hx + 28, y + h - 54)], fill=(150, 80, 50))
        _box(d, hx + 22, y + h - 30, hx + 34, y + h - 16, (90, 70, 50))
    for i in range(4):
        d.arc([x + 12 + i * 58, y + h - 18, x + 44 + i * 58, y + h - 6], start=180, end=360, fill=(180, 210, 235), width=2)
    d.polygon([(x + 8, y + 22), (x + 40, y + 4), (x + 72, y + 22)], fill=(150, 160, 175))


def sc_nobel(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (226, 232, 238))
    cx, cy = x + 78, y + 30
    d.polygon([(cx - 14, cy - 26), (cx - 2, cy - 6), (cx + 10, cy - 26), (cx + 22, cy - 26), (cx + 8, cy - 2), (cx - 4, cy - 2)], fill=(36, 72, 150))
    _disc(d, cx, cy + 14, 18, 18, GOLD, outline=(160, 130, 40), width=2)
    d.text((cx - 6, cy + 6), "N", font=F(SERIF_B, 16), fill=(90, 66, 20))
    tx, ty = x + 160, y + 16
    _box(d, tx, ty, tx + 34, ty + 8, (120, 90, 52))
    _box(d, tx, ty + 8, tx + 6, ty + 34, (120, 90, 52))
    _box(d, tx + 28, ty + 8, tx + 34, ty + 34, (120, 90, 52))
    _box(d, tx - 4, ty + 34, tx + 38, ty + 40, (150, 122, 84))
    d.line([tx + 2, ty + 40, tx + 2, ty + 52], fill=(120, 90, 52), width=3)
    d.line([tx + 32, ty + 40, tx + 32, ty + 52], fill=(120, 90, 52), width=3)
    d.line([x + 130, y + 10, x + 150, y + 26], fill=RED, width=3)
    d.line([x + 150, y + 10, x + 130, y + 26], fill=RED, width=3)


def sc_hasina(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (196, 222, 238))
    px, py = x + 66, y + 24
    d.polygon([(px, py + 10), (px + 84, py), (px + 104, py + 6), (px + 84, py + 12), (px + 30, py + 14)], fill=WHITE, outline=INK)
    d.polygon([(px + 30, py + 12), (px + 48, py + 26), (px + 60, py + 12)], fill=BLUE)
    d.polygon([(px, py + 10), (px - 10, py - 4), (px + 6, py + 2)], fill=(22, 128, 74))
    for i in range(4):
        _disc(d, px + 55 + i * 12, py + 6, 3, 3, (120, 160, 200))
    g = y + h - 10
    _box(d, x, g, x + w, y + h, (120, 150, 110))
    _flag(d, x + w - 56, g - 36, 20, [(22, 128, 74)])
    _disc(d, x + w - 39, g - 26, 6, 5, (206, 32, 40))
    _box(d, x + 14, y + 40, x + 72, y + 58, WHITE, outline=RED, width=2)
    d.text((x + 22, y + 44), "16 DEC", font=F(SANS_B, 10), fill=RED)


SCENES = {
    "mall": sc_mall, "senate": sc_senate, "elnino": sc_elnino,
    "train": sc_train, "hormuz": sc_hormuz, "gaza": sc_gaza,
    "india": sc_india, "clipper": sc_clipper, "chess": sc_chess,
    "sudan": sc_sudan, "rbi": sc_rbi, "jobs": sc_jobs,
    "nepal": sc_nepal, "nobel": sc_nobel, "hasina": sc_hasina,
}


# --------------------------------------------------------------- map
LAND = [
    [(0.02, 0.30), (0.10, 0.16), (0.24, 0.12), (0.32, 0.20), (0.30, 0.34), (0.24, 0.44), (0.16, 0.48), (0.08, 0.42), (0.03, 0.36)],
    [(0.20, 0.54), (0.28, 0.54), (0.31, 0.64), (0.27, 0.80), (0.22, 0.86), (0.19, 0.70)],
    [(0.44, 0.24), (0.52, 0.18), (0.58, 0.22), (0.57, 0.32), (0.50, 0.36), (0.45, 0.32)],
    [(0.44, 0.42), (0.56, 0.40), (0.60, 0.50), (0.56, 0.70), (0.50, 0.76), (0.45, 0.60)],
    [(0.58, 0.18), (0.78, 0.12), (0.90, 0.22), (0.86, 0.36), (0.74, 0.44), (0.66, 0.52), (0.60, 0.42), (0.58, 0.30)],
    [(0.70, 0.56), (0.82, 0.56), (0.84, 0.62), (0.72, 0.63)],
    [(0.80, 0.68), (0.90, 0.68), (0.91, 0.78), (0.81, 0.79)],
]


def draw_map(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (232, 238, 242), outline=INK)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED — PINS 1–15", font=F(SANS_B, 10), fill=INK)
    mx, my, mw, mh = x + 8, y + 22, w - 16, h - 42
    for poly in LAND:
        pts = [(mx + fx * mw, my + fy * mh) for fx, fy in poly]
        d.polygon(pts, fill=(196, 188, 164), outline=(150, 142, 118))
    for num, (fx, fy) in PINS.items():
        px, py = mx + fx * mw, my + fy * mh
        _disc(d, px, py, 8, 8, RED, outline=WHITE)
        label = str(num)
        tw = d.textlength(label, font=F(SANS_B, 8))
        d.text((px - tw / 2, py - 5), label, font=F(SANS_B, 8), fill=WHITE)
    d.text((x + 8, y + h - 16), "3 is global (no pin); 7 flew by Earth Thu night.",
           font=F(SANS_I, 8), fill=GREY)


# -------------------------------------------------------------- page
def hero(d, x, y, w, hgt, p):
    SCENES[p["scene"]](d, x, y, w, 150)
    pin_number(d, x + 7, y + 7, p["num"])
    badge(d, x + w - 7, y + 143, p["badge"], big=True)
    _box(d, x, y, x + w, y + 150, None, outline=INK)
    yy = y + 155
    d.text((x, yy), p["kicker"], font=F(SANS_B, 11), fill=RED)
    yy += 15
    head = fit_lines(d, p["headline"], F(SERIF_B, 20), w, 2, f"hero{p['num']} head")
    yy = put_lines(d, head, x, yy, F(SERIF_B, 20), INK, 22) + 3
    body = fit_lines(d, p["body"], F(SANS, 11), w, 3, f"hero{p['num']} body")
    yy = put_lines(d, body, x, yy, F(SANS, 11), INK, 13) + 3
    why = fit_lines(d, "WHY IT MATTERS  " + p["why"], F(SANS, 10), w, 2, f"hero{p['num']} why")
    for i, ln in enumerate(why):
        if i == 0:
            d.text((x, yy), "WHY IT MATTERS", font=F(SANS_B, 10), fill=RED)
            rest = ln[len("WHY IT MATTERS"):].strip()
            d.text((x + d.textlength("WHY IT MATTERS  ", font=F(SANS_B, 10)), yy), rest, font=F(SANS, 10), fill=INK)
        else:
            d.text((x, yy + i * 13), ln, font=F(SANS, 10), fill=INK)
    fy = y + hgt - 14
    d.text((x, fy), p["source"], font=F(SANS, 9), fill=GREY)
    cw = int(d.textlength(p["chip"], font=F(SANS_B, 9))) + 12
    chip(d, x + w - cw, fy - 2, p["chip"])


def card(d, x, y, w, hgt, p):
    SCENES[p["scene"]](d, x, y, w, 60)
    pin_number(d, x + 5, y + 5, p["num"], r=11)
    badge(d, x + w - 5, y + 55, p["label"])
    _box(d, x, y, x + w, y + 60, None, outline=INK)
    yy = y + 63
    kick = fit_lines(d, p["kicker"], F(SANS_B, 8), w, 1, f"card{p['num']} kick")
    yy = put_lines(d, kick, x, yy, F(SANS_B, 8), RED, 10) + 1
    head = fit_lines(d, p["headline"], F(SERIF_B, 13), w, 2, f"card{p['num']} head")
    yy = put_lines(d, head, x, yy, F(SERIF_B, 13), INK, 14) + 2
    body = fit_lines(d, p["body"], F(SANS, 10), w, 2, f"card{p['num']} body")
    put_lines(d, body, x, yy, F(SANS, 10), INK, 10)
    fy = y + hgt - 14
    src = fit_lines(d, p["source"], F(SANS, 8), w - 80, 1, f"card{p['num']} src")
    d.text((x, fy + 1), src[0], font=F(SANS, 8), fill=GREY)
    cw = int(d.textlength(p["chip"], font=F(SANS_B, 9))) + 12
    chip(d, x + w - cw, fy - 2, p["chip"])


def main(out):
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    _box(d, 4, 4, PAGE_W - 5, PAGE_H - 5, None, outline=INK)

    _box(d, 8, 8, 1016, 82, NAVY)
    d.text((18, 12), "THE WORLD ON FRIDAY", font=F(SANS_B, 12), fill=GOLD)
    meta1 = "15 DRAWN · 18 MORE · 12 REGIONS"
    meta2 = "SOURCES ON EVERY STORY · TIMES UTC"
    d.text((1016 - 10 - d.textlength(meta1, font=F(SANS_B, 10)), 12), meta1, font=F(SANS_B, 10), fill=WHITE)
    d.text((1016 - 10 - d.textlength(meta2, font=F(SANS, 9)), 26), meta2, font=F(SANS, 9), fill=CREAM)
    d.text((18, 26), "Friday 4 December 2026", font=F(SERIF_B, 42), fill=WHITE)

    hy, hh = 88, 290
    for i, p in enumerate(HEROES):
        hero(d, 8 + i * 338, hy, 328, hh, p)
    d.line([8, hy + hh + 4, 1016, hy + hh + 4], fill=INK, width=1)

    cy = hy + hh + 6
    ch = 138
    for r in range(3):
        for c in range(4):
            p = CARDS[r * 4 + c]
            card(d, 8 + c * 253, cy + r * (ch + 5), 245, ch, p)
    by = cy + 3 * ch + 10

    _box(d, 8, by, 1016, by + 20, NAVY)
    tl = fit_lines(d, TONIGHT, F(SANS, 9), 990, 1, "tonight")
    put_lines(d, tl, 16, by + 5, F(SANS, 9), WHITE, 11)
    by += 26

    _box(d, 8, by, 1016, by + 50, NAVY)
    d.text((16, by + 6), "FRIDAY", font=F(SANS_B, 12), fill=GOLD)
    d.text((16, by + 22), "IN NUMBERS", font=F(SANS_B, 12), fill=WHITE)
    cell = (1016 - 118) / 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = 118 + i * cell
        nw = d.textlength(num, font=F(SERIF_B, 28))
        d.text((cx + (cell - nw) / 2, by + 2), num, font=F(SERIF_B, 28), fill=WHITE)
        lw = d.textlength(label, font=F(SANS, 8))
        d.text((cx + (cell - lw) / 2, by + 35), label, font=F(SANS, 8), fill=CREAM)
        if i:
            d.line([cx, by + 6, cx, by + 44], fill=(70, 90, 130), width=1)
    by += 56

    draw_map(d, 8, by, 300, 94)
    ax = 318
    d.text((ax, by), "ALSO ON FRIDAY — STORIES 16–33", font=F(SANS_B, 11), fill=INK)
    d.text((1016 - d.textlength("every item names its source", font=F(SANS_I, 9)), by + 2),
           "every item names its source", font=F(SANS_I, 9), fill=GREY)
    d.line([ax, by + 16, 1016, by + 16], fill=RED, width=1)
    colw = 344
    per_col = 9
    for ci in range(2):
        cx = ax + ci * (colw + 10)
        for ri in range(per_col):
            idx = ci * per_col + ri
            if idx >= len(ALSO):
                break
            num, text, src = ALSO[idx]
            yy = by + 19 + ri * 10
            d.text((cx, yy), str(num), font=F(SANS_B, 8), fill=RED)
            full = f"{text} ({src})"
            lines = fit_lines(d, full, F(SANS, 8), colw - 24, 1, f"also{num}")
            d.text((cx + 24, yy), lines[0], font=F(SANS, 8), fill=INK)

    fy = by + 98
    assert fy + 20 <= 1018, f"page overflow fy={fy}"
    _box(d, 8, fy, 1016, fy + 20, (250, 240, 238), outline=RED)
    _box(d, 8, fy, 84, fy + 20, RED)
    d.text((16, fy + 1), "DATE", font=F(SANS_B, 9), fill=WHITE)
    d.text((16, fy + 10), "CHECK", font=F(SANS_B, 9), fill=WHITE)
    dcl = fit_lines(d, DATE_CHECK, F(SANS, 8), 920, 1, "datecheck")
    put_lines(d, dcl, 92, fy + 1, F(SANS, 8), INK, 10)
    fl = fit_lines(d, FOOTER, F(SANS, 7), 920, 1, "footer")
    put_lines(d, fl, 92, fy + 11, F(SANS, 7), GREY, 9)

    img.save(out, "PNG")
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
