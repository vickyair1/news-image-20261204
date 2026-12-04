#!/usr/bin/env python3
"""Friday 4 December 2026 front page, drawn entirely in code.

A 1024x1024 broadsheet built to be read at thumbnail size: a deck
naming the day, a navy band of the day's six key figures, three
lead stories with tall drawn scenes and big number badges, twelve
more pictured stories, a pinned world map, and sixteen further
dated stories. Every story carries its source and a confidence
chip; news from earlier days is fenced off at the foot.

No network, no clock, no randomness: the same bytes every run.
Usage: python3 draw.py [output.png]
"""
import sys

from PIL import Image, ImageDraw, ImageFont

from data import ALSO, CARDS, DATE_CHECK, DECK, FOOTER, HEROES, NUMBERS, PINS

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
ORANGE = (240, 130, 40)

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
    fnt = F(SANS_B, 16 if big else 11)
    w = int(d.textlength(label, font=fnt)) + 16
    hgt = 27 if big else 19
    d.rectangle([x_right - w, y_bottom - hgt, x_right, y_bottom], fill=RED)
    d.text((x_right - w + 8, y_bottom - hgt + (5 if big else 3)), label, font=fnt, fill=WHITE)


def tag(d, x, y, label):
    fnt = F(SANS_B, 11)
    w = int(d.textlength(label, font=fnt)) + 14
    d.rectangle([x, y, x + w, y + 18], fill=NAVY)
    d.text((x + 7, y + 3), label, font=fnt, fill=WHITE)


# ------------------------------------------------------------ scenes
def _box(d, x0, y0, x1, y1, fill, outline=None, width=1):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)


def _disc(d, cx, cy, rx, ry, fill, outline=None, width=1):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill, outline=outline, width=width)


def _flame(d, cx, base_y, tall, wide=11):
    d.polygon([(cx - wide, base_y), (cx, base_y - tall), (cx + wide, base_y)], fill=(240, 130, 40))
    d.polygon([(cx - wide // 2, base_y), (cx, base_y - tall * 3 // 5), (cx + wide // 2, base_y)], fill=(250, 200, 80))


def _flag(d, x, top, hgt, stripes, canton=None):
    d.line([x, top, x, top + hgt + 16], fill=INK, width=2)
    band = hgt // len(stripes)
    for i, col in enumerate(stripes):
        _box(d, x, top + i * band, x + 30, top + (i + 1) * band, col)
    if canton is not None:
        _box(d, x, top, x + 9, top + hgt, canton)


def _star(d, cx, cy, r, fill):
    pts = []
    import math
    for i in range(16):
        ang = i * math.pi / 8
        rr = r if i % 2 == 0 else r // 3
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def sc_mall(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (34, 38, 54))
    _disc(d, x + w - 40, y + 26, 15, 15, (246, 238, 218))
    g = y + h - 30
    mx, mw, mh = x + 58, 224, 92
    _box(d, mx, g - mh, mx + mw, g, (206, 198, 176))
    _box(d, mx - 8, g - mh - 8, mx + mw + 8, g - mh, (90, 84, 70))
    for r in range(3):
        for c in range(7):
            wx = mx + 14 + c * 30
            wy = g - mh + 14 + r * 30
            _box(d, wx, wy, wx + 21, wy + 21, (52, 54, 60) if (r + c) % 3 else (150, 176, 200))
    _flame(d, mx + 56, g - mh - 8, 42, 28)
    _flame(d, mx + 168, g - mh - 8, 32, 22)
    for i in range(5):
        _disc(d, mx + 62 + i * 34, g - mh - 34 - i * 3, 18, 8, (150, 150, 158))
    _box(d, x + 20, g - 74, x + 52, g - 42, (36, 72, 150))
    d.text((x + 28, g - 68), "M", font=F(SANS_B, 17), fill=WHITE)
    d.line([x + 36, g - 42, x + 36, g], fill=WHITE, width=3)
    dx, dy = x + 92, y + 24
    d.line([dx - 60, dy - 8, dx - 8, dy + 2], fill=(230, 90, 70), width=3)
    _disc(d, dx, dy + 1, 11, 5, WHITE)
    d.line([dx - 18, dy - 8, dx + 18, dy + 8], fill=WHITE, width=3)
    d.line([dx - 18, dy + 8, dx + 18, dy - 8], fill=WHITE, width=3)
    _box(d, x, g, x + w, y + h, (56, 56, 62))
    for i in range(7):
        cx = x + 104 + i * 34
        _box(d, cx - 4, g + 13, cx + 4, g + 24, (240, 236, 220))
        _disc(d, cx, g + 8, 2, 5, (250, 190, 70))
    tag(d, x + 8, y + h - 26, "KYIV · DAY OF MOURNING")


def sc_hormuz(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (24, 44, 74))
    sea = y + h - 46
    _box(d, x, sea, x + w, y + h, (30, 84, 130))
    for i in range(6):
        d.arc([x + 12 + i * 56, sea + 10, x + 44 + i * 56, sea + 22], start=180, end=360, fill=(150, 196, 230), width=2)
    hx, hw = x + 36, 236
    hy = sea - 26
    d.polygon([(hx, hy), (hx + hw, hy), (hx + hw - 22, hy + 22), (hx + 18, hy + 22)], fill=(40, 46, 56))
    _box(d, hx + 18, hy - 14, hx + 120, hy, (150, 60, 44))
    _box(d, hx + 196, hy - 30, hx + 228, hy, WHITE)
    _box(d, hx + 204, hy - 38, hx + 228, hy - 30, (206, 32, 40))
    for i in range(5):
        _disc(d, hx + 34 + i * 20, hy + 8, 3, 3, (250, 210, 90))
    _star(d, hx + hw + 16, hy + 2, 34, (250, 200, 80))
    _star(d, hx + hw + 16, hy + 2, 20, (240, 120, 40))
    d.line([x + 20, y + 34, x + w - 70, y + 34], fill=(246, 238, 218), width=2)
    for i in range(5):
        _disc(d, x + 40 + i * 48, y + 34, 3, 3, (246, 238, 218))
    mx, my = x + w - 44, sea + 26
    _disc(d, mx, my, 11, 11, INK, outline=WHITE, width=1)
    for a in range(8):
        import math
        d.line([mx + 10 * math.cos(a * math.pi / 4), my + 10 * math.sin(a * math.pi / 4),
                mx + 17 * math.cos(a * math.pi / 4), my + 17 * math.sin(a * math.pi / 4)], fill=INK, width=3)
    _flag(d, x + 16, y + 10, 18, [(22, 128, 74), WHITE, (206, 32, 40)])
    tag(d, x + 8, y + h - 26, "STRAIT OF HORMUZ")


def sc_kim(d, x, y, w, h):
    # Card-scale dawn return: sun, armoured train, destination sign.
    _box(d, x, y, x + w, y + h, (250, 214, 160))
    _disc(d, x + 34, y + 20, 15, 15, (250, 210, 90))
    _box(d, x + 104, y + 6, x + 216, y + 24, WHITE, outline=INK, width=1)
    d.text((x + 111, y + 10), "TO PYONGYANG", font=F(SANS_B, 10), fill=INK)
    d.polygon([(x + 220, y + 15), (x + 234, y + 10), (x + 234, y + 20)], fill=RED)
    ty = y + h - 22
    _box(d, x + 8, ty, x + w - 8, ty + 16, (34, 92, 58))
    _box(d, x + 8, ty + 7, x + w - 8, ty + 9, GOLD)
    for i in range(5):
        _box(d, x + 18 + i * 44, ty + 3, x + 38 + i * 44, ty + 12, (220, 232, 240))
    _box(d, x, ty + 17, x + w, y + h, (120, 110, 96))


def sc_rbihero(d, x, y, w, h):
    # Bold hero: RBI tower, giant rate, rising arrow 5.50 -> 6.00.
    _box(d, x, y, x + w, y + h, (16, 34, 62))
    g = y + h - 34
    _box(d, x, g, x + w, y + h, (10, 22, 42))
    hx, hw = x + 26, 128
    _box(d, hx, g - 86, hx + hw, g, (238, 240, 242))
    d.polygon([(hx - 10, g - 86), (hx + hw + 10, g - 86), (hx + hw // 2, g - 112)], fill=(150, 160, 175))
    for i in range(5):
        _box(d, hx + 14 + i * 24, g - 72, hx + 24 + i * 24, g - 8, (120, 140, 168))
    d.text((hx + 38, g - 104), "RBI", font=F(SANS_B, 16), fill=NAVY)
    _disc(d, hx + 64, g - 122, 12, 12, GOLD, outline=(160, 130, 40), width=2)
    d.text((hx + 56, g - 129), "Rs", font=F(SANS_B, 11), fill=(90, 66, 20))
    d.text((x + 176, y + 16), "6.00%", font=F(SERIF_B, 44), fill=WHITE)
    d.text((x + 178, y + 66), "REPO RATE", font=F(SANS_B, 12), fill=GOLD)
    ax, ay = x + 180, y + 104
    d.line([ax, ay + 26, ax + 52, ay + 12, ax + 96, ay - 8], fill=(250, 120, 90), width=5)
    d.polygon([(ax + 96, ay - 8), (ax + 80, ay - 10), (ax + 90, ay + 4)], fill=(250, 120, 90))
    d.text((ax, ay - 18), "5.50%", font=F(SANS_B, 11), fill=CREAM)
    d.text((ax + 78, ay + 2), "+50bp", font=F(SANS_B, 13), fill=(250, 170, 130))
    tag(d, x + 8, y + h - 26, "RBI · MUMBAI · FRIDAY")


def sc_senate(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (230, 220, 198))
    _box(d, x + 14, y + 8, x + w - 14, y + 28, (110, 84, 54))
    for i in range(7):
        cx = x + 36 + i * 30
        _disc(d, cx, y + 18, 7, 7, (70, 56, 44))
    _box(d, x + 14, y + 28, x + w - 14, y + 32, (150, 122, 84))
    cx = x + 126
    _disc(d, cx, y + 44, 8, 8, (70, 56, 44))
    d.polygon([(cx - 13, y + h - 4), (cx, y + 50), (cx + 13, y + h - 4)], fill=(52, 58, 78))
    gx, gy = x + w - 62, y + 34
    _box(d, gx, gy, gx + 40, gy + 20, (28, 60, 40), outline=GOLD, width=2)
    d.text((gx + 6, gy + 3), "GPU", font=F(SANS_B, 11), fill=(140, 230, 160))
    _box(d, x + 14, y + 36, x + 96, y + 56, None, outline=RED, width=3)
    d.text((x + 21, y + 40), "SMUGGLED", font=F(SANS_B, 10), fill=RED)


def sc_italy(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (196, 222, 238))
    _box(d, x + 16, y + 16, x + 80, y + h - 10, (206, 190, 160))
    for i in range(3):
        ax = x + 22 + i * 19
        _box(d, ax, y + 28, ax + 12, y + h - 16, (120, 100, 70))
        d.pieslice([ax, y + 20, ax + 12, y + 32], start=180, end=360, fill=(120, 100, 70))
    ty = y + h - 30
    _box(d, x + 96, ty - 16, x + w - 14, ty, (206, 32, 40))
    _box(d, x + 96, ty - 16, x + w - 14, ty - 11, WHITE)
    for i in range(4):
        _box(d, x + 104 + i * 30, ty - 9, x + 120 + i * 30, ty - 3, (220, 232, 240))
    d.line([x + 90, ty + 2, x + w - 10, ty + 2], fill=INK, width=2)
    px = x + 112
    d.line([px, y + 10, px, y + 34], fill=INK, width=2)
    _box(d, px - 26, y + 6, px + 26, y + 24, WHITE, outline=RED, width=2)
    d.text((px - 21, y + 9), "STRIKE", font=F(SANS_B, 10), fill=RED)
    d.line([x + w - 40, y + 12, x + w - 18, y + 34], fill=RED, width=4)
    d.line([x + w - 18, y + 12, x + w - 40, y + 34], fill=RED, width=4)


def sc_jobs(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (238, 240, 242))
    g = y + h - 12
    d.line([x + 20, g, x + w - 14, g], fill=INK, width=2)
    _box(d, x + 44, g - 34, x + 76, g, BLUE)
    d.text((x + 48, g - 47), "165k", font=F(SANS_B, 10), fill=NAVY)
    d.text((x + 50, g + 2), "OCT", font=F(SANS_B, 8), fill=GREY)
    for yy in range(g - 22, g, 6):
        d.line([x + 104, yy, x + 136, yy], fill=(196, 116, 28), width=3)
    _box(d, x + 104, g - 24, x + 136, g, None, outline=(196, 116, 28), width=2)
    d.text((x + 102, g - 38), "~90k?", font=F(SANS_B, 10), fill=(196, 116, 28))
    d.text((x + 110, g + 2), "NOV", font=F(SANS_B, 8), fill=GREY)
    d.text((x + w - 76, y + 6), "181k", font=F(SERIF_B, 19), fill=RED)
    d.text((x + w - 76, y + 28), "claims: 1969 low", font=F(SANS_B, 8), fill=NAVY)


def sc_gonzalez(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (196, 222, 238))
    px, py = x + 40, y + 12
    d.polygon([(px, py + 12), (px + 110, py), (px + 136, py + 8), (px + 110, py + 16), (px + 36, py + 18)], fill=WHITE, outline=INK)
    d.polygon([(px + 38, py + 16), (px + 62, py + 34), (px + 78, py + 16)], fill=BLUE)
    d.polygon([(px, py + 12), (px - 12, py - 4), (px + 8, py + 2)], fill=(206, 32, 40))
    for i in range(5):
        _disc(d, px + 72 + i * 13, py + 8, 3, 3, (120, 160, 200))
    g = y + h - 10
    _box(d, x, g - 6, x + w, y + h, (110, 140, 100))
    _flag(d, x + w - 52, g - 34, 20, [(250, 210, 60), (30, 80, 160), (206, 32, 40)])
    for i in range(6):
        _disc(d, x + 24 + i * 24, g - 8, 4, 4, (70, 56, 44))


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


def sc_bitcoin(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (250, 246, 235))
    cx, cy = x + 52, y + h // 2
    _disc(d, cx, cy, 24, 24, (247, 147, 26), outline=(200, 110, 10), width=2)
    d.text((cx - 8, cy - 13), "B", font=F(SERIF_B, 24), fill=WHITE)
    pts = [(x + 96, y + 12), (x + 136, y + 22), (x + 168, y + 18), (x + 204, y + 42), (x + w - 18, y + h - 14)]
    d.line(pts, fill=RED, width=4)
    d.polygon([(x + w - 18, y + h - 14), (x + w - 34, y + h - 16), (x + w - 24, y + h - 28)], fill=RED)
    d.line([x + 92, y + h - 10, x + w - 12, y + h - 10], fill=INK, width=2)


def sc_keonhee(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (232, 226, 206))
    g = y + h - 10
    hx, hw = x + 14, 112
    d.polygon([(hx - 8, g - 36), (hx + hw + 8, g - 36), (hx + hw // 2, g - 54)], fill=(150, 130, 100))
    _box(d, hx, g - 36, hx + hw, g - 30, (222, 210, 182))
    for i in range(5):
        _box(d, hx + 12 + i * 24, g - 28, hx + 20 + i * 24, g - 4, (170, 150, 115))
    _box(d, hx - 6, g - 4, hx + hw + 6, g, (150, 130, 100))
    gx, gy = x + w - 88, y + 8
    d.polygon([(gx + 10, gy + 16), (gx + 34, gy + 16), (gx + 40, gy + 40), (gx + 4, gy + 40)], fill=(206, 32, 40))
    d.arc([gx + 12, gy + 2, gx + 32, gy + 20], start=180, end=360, fill=INK, width=3)
    d.line([x + w - 26, y + 8, x + w - 46, y + 26], fill=(90, 66, 38), width=5)
    _box(d, x + w - 52, y + 24, x + w - 36, y + 32, (90, 66, 38))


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


def sc_sydney(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (250, 230, 190))
    _disc(d, x + 44, y + 26, 20, 20, (247, 147, 26))
    for a in range(8):
        import math
        d.line([x + 44 + 24 * math.cos(a * math.pi / 4), y + 26 + 24 * math.sin(a * math.pi / 4),
                x + 44 + 31 * math.cos(a * math.pi / 4), y + 26 + 31 * math.sin(a * math.pi / 4)], fill=(247, 147, 26), width=3)
    d.arc([x + 70, y + 18, x + 190, y + h + 30], start=180, end=360, fill=(90, 90, 100), width=4)
    d.line([x + 70, y + h - 18, x + 190, y + h - 18], fill=(90, 90, 100), width=3)
    for i in range(5):
        d.line([x + 86 + i * 22, y + 30 + (6 if i in (0, 4) else 0), x + 86 + i * 22, y + h - 18], fill=(90, 90, 100), width=2)
    tx = x + w - 44
    d.rounded_rectangle([tx, y + 8, tx + 20, y + h - 22], radius=9, outline=INK, width=2)
    _box(d, tx + 5, y + 14, tx + 15, y + h - 26, (226, 60, 50))
    _disc(d, tx + 10, y + h - 14, 13, 13, (226, 60, 50), outline=INK, width=2)
    d.text((tx - 34, y + 10), "41C", font=F(SANS_B, 12), fill=RED)


def sc_darfur(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (232, 214, 178))
    g = y + h - 10
    _box(d, x, g, x + w, y + h, (190, 150, 96))
    hx, hw = x + 62, 120
    _box(d, hx, g - 30, hx + hw, g, (240, 236, 220))
    d.polygon([(hx - 8, g - 30), (hx + hw + 8, g - 30), (hx + hw // 2, g - 48)], fill=(150, 80, 50))
    _disc(d, hx + 62, g - 38, 14, 6, (40, 36, 30))
    _box(d, hx + 16, g - 22, hx + 30, g - 4, (120, 100, 70))
    _box(d, hx + 84, g - 22, hx + 98, g - 4, (120, 100, 70))
    dx, dy = x + 52, y + 14
    _disc(d, dx, dy, 7, 4, INK)
    d.line([dx - 18, dy - 6, dx + 18, dy + 6], fill=INK, width=3)
    d.line([dx - 18, dy + 6, dx + 18, dy - 6], fill=INK, width=3)
    d.line([dx + 10, dy + 6, hx + 52, g - 40], fill=(230, 90, 70), width=2)
    _flag(d, x + w - 46, y + 8, 20, [(30, 100, 180)])
    d.text((x + w - 42, y + 12), "UN", font=F(SANS_B, 9), fill=WHITE)


def sc_elnino(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (14, 26, 54))
    cx, cy = x + 92, y + h // 2 + 2
    for r, col in [(48, (180, 40, 40)), (37, (226, 90, 40)), (26, (240, 140, 40)), (15, (250, 200, 80))]:
        _disc(d, cx, cy, r, r * 2 // 3, col)
    d.text((cx - 26, cy - 8), "PACIFIC", font=F(SANS_B, 10), fill=WHITE)
    tx = x + w - 78
    d.rounded_rectangle([tx, y + 8, tx + 22, y + h - 24], radius=10, outline=WHITE, width=2)
    _box(d, tx + 5, y + 14, tx + 17, y + h - 28, (226, 60, 50))
    _disc(d, tx + 11, y + h - 15, 15, 15, (226, 60, 50), outline=WHITE, width=2)
    d.text((tx + 26, y + 12), "+3.7C", font=F(SANS_B, 12), fill=WHITE)


def sc_jobshero(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (16, 34, 62))
    axis = y + h - 42
    d.line([x + 18, axis, x + w - 14, axis], fill=WHITE, width=2)
    # expected +90k ghost bar
    ex = x + 44
    _box(d, ex, axis - 96, ex + 52, axis, (70, 90, 130), outline=(150, 170, 205), width=1)
    d.text((ex - 2, axis - 112), "+90k", font=F(SANS_B, 13), fill=(170, 195, 230))
    d.text((ex - 4, axis + 6), "EXPECTED", font=F(SANS_B, 9), fill=(170, 195, 230))
    # actual -6,000 red bar below axis
    ax = x + 140
    _box(d, ax, axis, ax + 52, axis + 26, (226, 60, 50))
    d.text((ax - 8, axis + 30), "ACTUAL", font=F(SANS_B, 9), fill=(255, 170, 160))
    # giant figure
    d.text((x + 202, y + 28), "-6,000", font=F(SERIF_B, 33), fill=WHITE)
    d.text((x + 204, y + 70), "jobs in November", font=F(SANS_B, 12), fill=GOLD)
    d.text((x + 204, y + 88), "jobless rate 4.0%", font=F(SANS, 11), fill=CREAM)
    d.line([(x + 108, axis - 96), (x + 140, axis + 2)], fill=(226, 60, 50), width=3)
    d.polygon([(x + 140, axis + 2), (x + 124, axis - 4), (x + 132, axis - 14)], fill=(226, 60, 50))


def sc_papua(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (196, 208, 220))
    # ridges
    d.polygon([(x, y + h - 58), (x + 70, y + 34), (x + 140, y + h - 58)], fill=(90, 110, 96))
    d.polygon([(x + 100, y + h - 58), (x + 190, y + 20), (x + 280, y + h - 58)], fill=(70, 94, 82))
    d.polygon([(x + 230, y + h - 58), (x + 300, y + 44), (x + w, y + h - 58)], fill=(90, 110, 96))
    _box(d, x, y + h - 58, x + w, y + h, (150, 140, 110))
    # smoke column
    for i in range(5):
        _disc(d, x + 196 + i * 4, y + 66 - i * 13, 13 - i, 9 - i // 2, (120, 122, 126))
    _flame(d, x + 196, y + h - 56, 26, 12)
    _flame(d, x + 210, y + h - 56, 18, 9)
    # displacement tents
    for i, tx in enumerate([x + 16, x + 66, x + 116, x + 166]):
        ty = y + h - 34
        d.polygon([(tx, ty + 20), (tx + 20, ty), (tx + 40, ty + 20)], fill=(232, 226, 206), outline=(120, 110, 84))
        d.polygon([(tx + 16, ty + 20), (tx + 20, ty + 10), (tx + 24, ty + 20)], fill=(90, 80, 60))
    d.text((x + 36, y + 10), "11,111 DISPLACED", font=F(SANS_B, 12), fill=NAVY)


def sc_kospi(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (250, 246, 235))
    pts = [(x + 12, y + 34), (x + 52, y + 22), (x + 88, y + 12), (x + 118, y + 16),
           (x + 150, y + 30), (x + 182, y + 44), (x + w - 56, y + h - 10)]
    d.line(pts, fill=RED, width=4)
    d.polygon([(x + w - 56, y + h - 10), (x + w - 72, y + h - 12), (x + w - 62, y + h - 24)], fill=RED)
    d.line([x + 10, y + h - 8, x + w - 50, y + h - 8], fill=INK, width=2)
    d.text((x + w - 48, y + 10), "5,241", font=F(SERIF_B, 16), fill=INK)
    d.text((x + w - 48, y + 30), "close", font=F(SANS_B, 10), fill=GREY)


def sc_wool(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (20, 60, 40))
    cx, cy = x + 52, y + h // 2
    d.polygon([(cx - 26, cy - 22), (cx + 26, cy - 22), (cx + 26, cy + 4),
               (cx, cy + 24), (cx - 26, cy + 4)], fill=(240, 244, 240), outline=GOLD, width=2)
    _box(d, cx - 9, cy - 2, cx + 9, cy + 12, (168, 24, 44))
    d.arc([cx - 7, cy - 14, cx + 7, cy + 2], start=180, end=360, fill=(168, 24, 44), width=3)
    _disc(d, cx, cy + 5, 3, 3, WHITE)
    d.text((x + 96, y + 8), "14M", font=F(SERIF_B, 26), fill=WHITE)
    d.text((x + 98, y + 38), "hacked", font=F(SANS_B, 11), fill=GOLD)
    # price tag slashed
    tx, ty = x + w - 52, y + 12
    d.polygon([(tx, ty), (tx + 34, ty), (tx + 40, ty + 16), (tx + 6, ty + 16)], fill=(250, 210, 60))
    d.line([tx - 2, ty + 18, tx + 42, ty - 2], fill=(226, 60, 50), width=3)


def sc_court(d, x, y, w, h):
    _box(d, x, y, x + w, y + h, (232, 226, 206))
    g = y + h - 10
    hx, hw = x + 30, 150
    d.polygon([(hx - 8, g - 34), (hx + hw + 8, g - 34), (hx + hw // 2, g - 52)], fill=(150, 130, 100))
    _box(d, hx, g - 34, hx + hw, g - 28, (222, 210, 182))
    for i in range(6):
        _box(d, hx + 10 + i * 24, g - 26, hx + 18 + i * 24, g - 4, (170, 150, 115))
    _box(d, hx - 6, g - 4, hx + hw + 6, g, (150, 130, 100))
    # gavel
    gx, gy = x + w - 56, y + 12
    d.line([gx + 22, gy + 30, gx + 4, gy + 12], fill=(90, 66, 38), width=5)
    _box(d, gx - 4, gy, gx + 16, gy + 10, (90, 66, 38))
    _box(d, gx - 8, gy + 32, gx + 26, gy + 38, (90, 66, 38))
    d.text((x + w - 52, y + h - 22), "14:30", font=F(SANS_B, 12), fill=RED)


SCENES = {
    "mall": sc_mall, "hormuz": sc_hormuz, "kim": sc_kim, "rbihero": sc_rbihero,
    "senate": sc_senate, "italy": sc_italy, "jobs": sc_jobs,
    "gonzalez": sc_gonzalez, "gaza": sc_gaza, "chess": sc_chess,
    "bitcoin": sc_bitcoin, "keonhee": sc_keonhee, "rbi": sc_rbi,
    "sydney": sc_sydney, "darfur": sc_darfur, "elnino": sc_elnino,
    "jobshero": sc_jobshero, "papua": sc_papua, "kospi": sc_kospi,
    "wool": sc_wool, "court": sc_court,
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
    d.text((x + 8, y + h - 16), "15 is global (no pin).",
           font=F(SANS_I, 8), fill=GREY)


# -------------------------------------------------------------- page
def hero(d, x, y, w, hgt, p):
    SCENES[p["scene"]](d, x, y, w, 168)
    pin_number(d, x + 7, y + 7, p["num"])
    badge(d, x + w - 7, y + 161, p["badge"], big=True)
    _box(d, x, y, x + w, y + 168, None, outline=INK)
    yy = y + 173
    d.text((x, yy), p["kicker"], font=F(SANS_B, 11), fill=RED)
    yy += 15
    head = fit_lines(d, p["headline"], F(SERIF_B, 20), w, 2, f"hero{p['num']} head")
    yy = put_lines(d, head, x, yy, F(SERIF_B, 20), INK, 22) + 3
    body = fit_lines(d, p["body"], F(SANS, 11), w, 2, f"hero{p['num']} body")
    yy = put_lines(d, body, x, yy, F(SANS, 11), INK, 13) + 3
    d.text((x, yy), "WHY IT MATTERS", font=F(SANS_B, 10), fill=RED)
    wx = x + d.textlength("WHY IT MATTERS  ", font=F(SANS_B, 10))
    why = fit_lines(d, p["why"], F(SANS, 10), x + w - wx, 1, f"hero{p['num']} why")
    d.text((wx, yy), why[0], font=F(SANS, 10), fill=INK)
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
    yy = put_lines(d, head, x, yy, F(SERIF_B, 13), INK, 13) + 2
    body = fit_lines(d, p["body"], F(SANS, 10), w, 2, f"card{p['num']} body")
    put_lines(d, body, x, yy, F(SANS, 10), INK, 10)
    fy = y + hgt - 12
    src = fit_lines(d, p["source"], F(SANS, 8), w - 80, 1, f"card{p['num']} src")
    d.text((x, fy + 1), src[0], font=F(SANS, 8), fill=GREY)
    cw = int(d.textlength(p["chip"], font=F(SANS_B, 9))) + 12
    chip(d, x + w - cw, fy - 2, p["chip"])


def main(out):
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    _box(d, 4, 4, PAGE_W - 5, PAGE_H - 5, None, outline=INK)

    _box(d, 8, 8, 1016, 94, NAVY)
    d.text((18, 12), "THE WORLD IN ONE DAY", font=F(SANS_B, 12), fill=GOLD)
    meta1 = "31 SOURCED STORIES · 15 DRAWN · 12 REGIONS"
    meta2 = "SOURCES ON EVERY STORY · TIMES UTC"
    d.text((1016 - 10 - d.textlength(meta1, font=F(SANS_B, 10)), 12), meta1, font=F(SANS_B, 10), fill=WHITE)
    d.text((1016 - 10 - d.textlength(meta2, font=F(SANS, 9)), 26), meta2, font=F(SANS, 9), fill=CREAM)
    d.text((18, 26), "Friday 4 December 2026", font=F(SERIF_B, 42), fill=WHITE)
    dl = fit_lines(d, DECK, F(SANS_B, 12), 990, 1, "deck")
    d.text((18, 76), dl[0], font=F(SANS_B, 12), fill=GOLD)

    by = 98
    _box(d, 8, by, 1016, by + 54, NAVY)
    d.text((16, by + 8), "FRIDAY", font=F(SANS_B, 12), fill=GOLD)
    d.text((16, by + 24), "IN NUMBERS", font=F(SANS_B, 12), fill=WHITE)
    cell = (1016 - 118) / 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = 118 + i * cell
        size = 28 if len(num) <= 5 else 23
        nw = d.textlength(num, font=F(SERIF_B, size))
        d.text((cx + (cell - nw) / 2, by + 3), num, font=F(SERIF_B, size), fill=WHITE)
        lw = d.textlength(label, font=F(SANS, 8))
        d.text((cx + (cell - lw) / 2, by + 39), label, font=F(SANS, 8), fill=CREAM)
        if i:
            d.line([cx, by + 6, cx, by + 48], fill=(70, 90, 130), width=1)
    by += 58

    hy, hh = by, 288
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

    draw_map(d, 8, by, 300, 88)
    ax = 318
    d.text((ax, by), "ALSO ON FRIDAY — STORIES 16–31", font=F(SANS_B, 11), fill=INK)
    d.text((1016 - d.textlength("every item names its source", font=F(SANS_I, 9)), by + 2),
           "every item names its source", font=F(SANS_I, 9), fill=GREY)
    d.line([ax, by + 16, 1016, by + 16], fill=RED, width=1)
    colw = 344
    per_col = 8
    for ci in range(2):
        cx = ax + ci * (colw + 10)
        for ri in range(per_col):
            idx = ci * per_col + ri
            if idx >= len(ALSO):
                break
            num, text, src = ALSO[idx]
            yy = by + 20 + ri * 10
            d.text((cx, yy), str(num), font=F(SANS_B, 8), fill=RED)
            full = f"{text} ({src})"
            lines = fit_lines(d, full, F(SANS, 8), colw - 24, 1, f"also{num}")
            d.text((cx + 24, yy), lines[0], font=F(SANS, 8), fill=INK)

    fy = by + 92
    assert fy + 48 <= 1018, f"page overflow fy={fy}"
    _box(d, 8, fy, 1016, fy + 48, (250, 240, 238), outline=RED)
    _box(d, 8, fy, 84, fy + 48, RED)
    d.text((16, fy + 6), "DATE", font=F(SANS_B, 10), fill=WHITE)
    d.text((16, fy + 20), "CHECK", font=F(SANS_B, 10), fill=WHITE)
    dcl = fit_lines(d, DATE_CHECK, F(SANS, 9), 920, 2, "datecheck")
    put_lines(d, dcl, 92, fy + 4, F(SANS, 9), INK, 11)
    fl = fit_lines(d, FOOTER, F(SANS, 8), 920, 2, "footer")
    put_lines(d, fl, 92, fy + 28, F(SANS, 8), GREY, 10)

    img.save(out, "PNG")
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
