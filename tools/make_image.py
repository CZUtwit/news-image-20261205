#!/usr/bin/env python3
"""Render the make.fun news-image entry for Saturday 5 December 2026 (v3).

Deterministic Pillow drawing: a one-page world frontpage, 1024x1024 PNG.
31 sourced stories: 13 main cards with drawn scenes (numbers 1-13 on the
world map) and 18 in-brief items. Every story was first reported on
5 December 2026 (any time zone, per the competition rules). Stories from
other days are excluded in the DATE CHECK box and never counted.

v3 final edition: the day's scheduled events are results -
Hasan executed 19:17 UTC, Gambia polls closed, Hadjar maiden pole,
Sixers one-wicket WBBL title, Chelsea 3-0 Liverpool, Trump and Wu
into the UK final (Wu new world No.1), Reko Diq siege ended (eight
hostages killed, 1,000+ evacuated), Kyiv toll five hurt, Bitcoin
intraday low $40,833, NROL-132 liftoff 21:00 UTC.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "entry.png")

# Palette: navy masthead, warm paper, deep red accents (Dec 3 champion family).
NAVY = (13, 33, 64)
NAVY2 = (20, 48, 92)
PAPER = (250, 246, 236)
CREAM = (244, 237, 219)
INK = (28, 30, 36)
GREY = (94, 98, 108)
RED = (178, 34, 34)
DRED = (140, 24, 24)
GOLD = (201, 148, 38)
TEAL = (18, 110, 110)
GREEN = (34, 120, 70)
WHITE = (255, 255, 255)
LINE = (196, 188, 168)

F = "/usr/share/fonts/truetype/dejavu/"
SERIF = F + "DejaVuSerif-Bold.ttf"
SERIF_R = F + "DejaVuSerif.ttf"
SANS = F + "DejaVuSans.ttf"
SANSB = F + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(d, text, f):
    return d.textbbox((0, 0), text, font=f)[2]


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(d, t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrap(d, x, y, text, f, color, maxw, leading, max_lines=None):
    lines = wrap(d, text, f, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=f, fill=color)
        y += leading
    return y


def badge(d, x, y, text, fill=RED):
    f = font(SANSB, 11)
    w = tw(d, text, f) + 12
    d.rounded_rectangle([x, y, x + w, y + 17], 4, fill=fill)
    d.text((x + 6, y + 2.5), text, font=f, fill=WHITE)
    return w


def status_chip(d, x, y, status):
    colors = {
        "OFFICIAL": GREEN,
        "CONFIRMED": TEAL,
        "REPORTED": GOLD,
        "CLAIM": DRED,
        "DUE": NAVY2,
    }
    f = font(SANSB, 7.5)
    w = tw(d, status, f) + 8
    d.rounded_rectangle([x, y, x + w, y + 13], 3, fill=colors[status])
    d.text((x + 4, y + 2), status, font=f, fill=WHITE)
    return w


def header(d):
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 120], fill=RED)
    f_small = font(SANSB, 13)
    d.text((18, 10), "THE WORLD IN ONE DAY", font=f_small, fill=WHITE)
    right = "31 SOURCED STORIES · 13 DRAWN SCENES · 18 IN BRIEF · ALL TIMES UTC"
    d.text((W - 18 - tw(d, right, f_small), 10), right, font=f_small, fill=(210, 220, 240))
    f_date = font(SERIF, 52)
    date = "Saturday 5 December 2026"
    d.text(((W - tw(d, date, f_date)) / 2, 30), date, font=f_date, fill=WHITE)
    f_sub = font(SERIF_R, 16)
    sub = "Hasan executed at Fort Hood · Gambia counts marbles · Trump reaches UK final · Bitcoin $43K"
    d.text(((W - tw(d, sub, f_sub)) / 2, 90), sub, font=f_sub, fill=(246, 214, 160))


# (big number, caption, superscript story ref)
NUMBERS = [
    ("$40.8K", "BITCOIN INTRADAY LOW", "6"),
    ("1,000+", "EVACUATED AT REKO DIQ", "4"),
    ("1961", "FIRST EXECUTION SINCE", "5"),
    ("1:23.956", "HADJAR POLE LAP", "8"),
    ("M6.4", "FIJI EARTHQUAKE", "7"),
    ("21st", "FLIGHT OF BOOSTER B1088", "13"),
]


def numbers_band(d):
    d.rectangle([0, 120, W, 172], fill=CREAM)
    d.rectangle([0, 170, W, 172], fill=LINE)
    f_num = font(SERIF, 27)
    f_sup = font(SERIF, 13)
    f_cap = font(SANSB, 9)
    colw = W / 6
    for i, (num, cap, ref) in enumerate(NUMBERS):
        cx = i * colw + colw / 2
        nw = tw(d, num, f_num)
        d.text((cx - nw / 2, 126), num, font=f_num, fill=DRED)
        d.text((cx + nw / 2 + 2, 126), ref, font=f_sup, fill=DRED)
        d.text((cx - tw(d, cap, f_cap) / 2, 156), cap, font=f_cap, fill=GREY)
        if i:
            d.line([i * colw, 130, i * colw, 164], fill=LINE, width=1)


# ---------------------------------------------------------------- scenes
# Each painter draws one card's scene inside box (x, y, w, h).

def sky(d, x, y, w, h, top, bottom):
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([x, y + i, x + w, y + i], fill=c)


def sc_f16(d, x, y, w, h):
    sky(d, x, y, w, h, (28, 52, 96), (140, 180, 220))
    # sea
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(30, 92, 140))
    for i in range(6):
        yy = y + h * 0.68 + i * h * 0.05
        d.line([x + 6 + (i % 3) * 14, yy, x + 40 + (i % 3) * 14, yy], fill=(150, 200, 235), width=2)
    # jet silhouette diving
    cx, cy = x + w * 0.42, y + h * 0.38
    d.polygon([(cx - 52, cy + 10), (cx - 8, cy - 8), (cx + 40, cy + 16), (cx + 52, cy + 26),
               (cx + 6, cy + 12), (cx - 20, cy + 24)], fill=(18, 22, 34))
    d.polygon([(cx - 16, cy + 2), (cx - 30, cy + 22), (cx - 8, cy + 16)], fill=(18, 22, 34))
    # smoke trail
    for i in range(7):
        px = cx - 58 - i * 11
        py = cy + 8 - i * 5
        r = 4 + i * 1.6
        d.ellipse([px - r, py - r, px + r, py + r], fill=(200, 205, 212))
    # rescue drone boat
    bx, by = x + w * 0.66, y + h * 0.78
    d.polygon([(bx - 34, by), (bx + 34, by), (bx + 22, by + 10), (bx - 22, by + 10)], fill=(240, 240, 244))
    d.rectangle([bx - 8, by - 10, bx + 8, by], fill=(240, 240, 244))
    d.ellipse([bx - 4, by - 16, bx + 4, by - 9], fill=(240, 240, 244))
    d.line([bx + 40, by + 5, bx + 66, by + 5], fill=(200, 225, 245), width=2)
    # parachute figure
    px, py = x + w * 0.58, y + h * 0.52
    d.arc([px - 14, py - 12, px + 14, py + 8], 180, 360, fill=(255, 170, 60), width=3)
    d.line([px - 12, py - 2, px, py + 10], fill=(255, 170, 60), width=1)
    d.line([px + 12, py - 2, px, py + 10], fill=(255, 170, 60), width=1)
    d.ellipse([px - 3, py + 9, px + 3, py + 15], fill=(20, 24, 36))


def sc_gambia(d, x, y, w, h):
    sky(d, x, y, w, h, (255, 214, 140), (255, 240, 205))
    d.ellipse([x + w * 0.78, y + 8, x + w * 0.78 + 30, y + 38], fill=(255, 170, 60))
    # ground + officials counting marbles at a table
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(206, 172, 112))
    for i in range(5):
        px = x + 24 + i * (w * 0.13)
        py = y + h * 0.72
        d.ellipse([px - 5, py - 26, px + 5, py - 16], fill=(60, 42, 30))
        d.rectangle([px - 5, py - 16, px + 5, py], fill=[(178, 34, 34), (18, 110, 110), (201, 148, 38), (20, 48, 92), (34, 120, 70)][i])
    # ballot drum, lid open for the count
    dx, dy = x + w * 0.72, y + h * 0.52
    d.rectangle([dx - 22, dy, dx + 22, dy + h * 0.22], fill=(178, 34, 34))
    d.rectangle([dx - 22, dy, dx + 22, dy + 6], fill=(140, 24, 24))
    for i in range(4):
        mx = dx - 12 + i * 8
        d.ellipse([mx - 3, dy - 10 - (i % 2) * 3, mx + 3, dy - 4 - (i % 2) * 3], fill=(245, 245, 248), outline=(90, 90, 100))
    # counting banner
    d.rectangle([x + w * 0.58, y + 10, x + w * 0.58 + 64, y + 24], fill=NAVY)
    d.text((x + w * 0.58 + 6, y + 12), "COUNT", font=font(SANSB, 10), fill=WHITE)


def sc_kyiv(d, x, y, w, h):
    sky(d, x, y, w, h, (16, 22, 44), (52, 66, 104))
    # bomber silhouette
    bx, by = x + w * 0.3, y + h * 0.22
    d.polygon([(bx - 60, by), (bx - 14, by - 7), (bx + 58, by - 4), (bx + 66, by + 2),
               (bx + 10, by + 6), (bx - 30, by + 8)], fill=(10, 12, 20))
    d.polygon([(bx - 8, by - 2), (bx - 34, by + 14), (bx + 2, by + 7)], fill=(10, 12, 20))
    # missile arcs
    for k in range(3):
        sx = bx + 60 + k * 8
        pts = [(sx + t * w * 0.16, by + 6 + t * t * h * 0.55) for t in [i / 12 for i in range(13)]]
        d.line(pts, fill=(255, 170, 80), width=2)
        ex, ey = pts[-1]
        d.ellipse([ex - 5, ey - 5, ex + 5, ey + 5], fill=(255, 120, 60))
    # city skyline
    base = y + h
    for i, bw in enumerate([26, 18, 32, 20, 28, 16, 24, 30]):
        bx2 = x + 6 + i * (w / 8.2)
        bh = h * (0.22 + (i % 3) * 0.07)
        d.rectangle([bx2, base - bh, bx2 + bw, base], fill=(24, 30, 48))
        for wy in range(int(base - bh) + 5, int(base) - 6, 9):
            d.rectangle([bx2 + 4, wy, bx2 + 8, wy + 4], fill=(255, 205, 110))
    # air-defence streaks
    for k in range(2):
        sx = x + w * (0.62 + k * 0.14)
        d.line([sx, base - 6, sx + 34, base - h * 0.5], fill=(180, 220, 255), width=2)


def sc_mine(d, x, y, w, h):
    sky(d, x, y, w, h, (240, 196, 120), (250, 226, 170))
    # mountains
    d.polygon([(x, y + h * 0.62), (x + w * 0.3, y + h * 0.2), (x + w * 0.55, y + h * 0.62)], fill=(150, 110, 74))
    d.polygon([(x + w * 0.4, y + h * 0.62), (x + w * 0.7, y + h * 0.14), (x + w, y + h * 0.62)], fill=(128, 92, 60))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(196, 154, 96))
    # camp containers
    for i in range(4):
        cx = x + 12 + i * (w * 0.17)
        d.rectangle([cx, y + h * 0.66, cx + w * 0.14, y + h * 0.8], fill=[(200, 200, 204), (178, 34, 34), (18, 110, 110), (240, 240, 244)][i])
    # evacuation buses leaving the camp
    for i in range(2):
        bx = x + w * (0.62 + i * 0.18)
        by = y + h * 0.78
        d.rectangle([bx - 14, by - 8, bx + 14, by + 4], fill=(240, 240, 244))
        d.rectangle([bx - 12, by - 6, bx + 12, by - 2], fill=(120, 180, 225))
        d.ellipse([bx - 10, by + 2, bx - 4, by + 8], fill=(30, 32, 40))
        d.ellipse([bx + 4, by + 2, bx + 10, by + 8], fill=(30, 32, 40))
    # helicopter
    hx, hy = x + w * 0.76, y + h * 0.3
    d.ellipse([hx - 16, hy - 6, hx + 16, hy + 8], fill=(40, 48, 60))
    d.line([hx + 14, hy, hx + 34, hy - 4], fill=(40, 48, 60), width=3)
    d.line([hx - 26, hy - 12, hx + 26, hy - 12], fill=(40, 48, 60), width=2)
    d.line([hx, hy - 12, hx, hy - 5], fill=(40, 48, 60), width=2)


def sc_hasan(d, x, y, w, h):
    sky(d, x, y, w, h, (226, 220, 204), (244, 240, 228))
    # prison wall + tower
    d.rectangle([x, y + h * 0.55, x + w, y + h * 0.62], fill=(120, 116, 108))
    d.rectangle([x + w * 0.06, y + h * 0.2, x + w * 0.06 + 26, y + h * 0.62], fill=(140, 134, 124))
    d.rectangle([x + w * 0.06 - 3, y + h * 0.16, x + w * 0.06 + 29, y + h * 0.22], fill=(110, 104, 96))
    # firing-squad silhouettes
    for i in range(5):
        px = x + w * 0.42 + i * (w * 0.1)
        py = y + h * 0.62
        d.ellipse([px - 4, py - 24, px + 4, py - 16], fill=(34, 36, 44))
        d.rectangle([px - 4, py - 16, px + 4, py], fill=(34, 36, 44))
        d.line([px + 4, py - 14, px + 16, py - 18], fill=(34, 36, 44), width=2)
    # lone chair
    cx, cy = x + w * 0.9, y + h * 0.62
    d.rectangle([cx - 3, cy - 22, cx + 3, cy], fill=(90, 70, 50))
    d.line([cx - 9, cy - 12, cx + 9, cy - 12], fill=(90, 70, 50), width=3)
    # flag
    fx = x + w * 0.06 + 13
    d.line([fx, y + h * 0.16, fx, y + h * 0.02], fill=(80, 80, 84), width=2)
    d.rectangle([fx, y + h * 0.02, fx + 22, y + h * 0.02 + 11], fill=(178, 34, 34))


def sc_btc(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 26, 38))
    # falling line (closes Dec 2-4 + Dec 5 intraday low)
    vals = [58935, 52853, 45500, 40833]
    pts = []
    for i, v in enumerate(vals):
        px = x + 16 + i * (w - 44) / 3
        py = y + 14 + (58935 - v) / (58935 - 40000) * (h - 30)
        pts.append((px, py))
    d.line(pts, fill=(255, 90, 80), width=3)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 120, 110))
    labels = ["$58.9K", "$52.9K", "$45.5K", "$40.8K"]
    f = font(SANSB, 8)
    for (px, py), lab in zip(pts, labels):
        d.text((px - tw(d, lab, f) / 2, py - 12), lab, font=f, fill=(255, 190, 180))
    # bitcoin coin, bottom right clear of the line
    cx, cy = x + w - 20, y + h - 14
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(247, 147, 26))
    d.text((cx - 4, cy - 7), "B", font=font(SERIF, 13), fill=WHITE)


def sc_fiji(d, x, y, w, h):
    sky(d, x, y, w, h, (150, 205, 235), (215, 238, 250))
    # sea
    d.rectangle([x, y + h * 0.58, x + w, y + h], fill=(34, 110, 160))
    for i in range(4):
        yy = y + h * 0.66 + i * h * 0.08
        d.line([x + 8 + (i % 2) * 18, yy, x + 46 + (i % 2) * 18, yy], fill=(170, 215, 240), width=2)
    # island with palms
    ix, iy = x + w * 0.52, y + h * 0.6
    d.ellipse([ix - 42, iy - 10, ix + 42, iy + 12], fill=(226, 205, 150))
    d.polygon([(ix - 20, iy - 2), (ix, iy - 22), (ix + 22, iy - 2)], fill=(70, 150, 80))
    for sx in (-14, 6):
        d.line([ix + sx, iy - 8, ix + sx + 3, iy - 26], fill=(110, 80, 50), width=2)
        for a in (-30, -8, 14, 36):
            ex = ix + sx + 3 + 12 * math.cos(math.radians(a))
            ey = iy - 26 + 7 * math.sin(math.radians(a)) - 4
            d.line([ix + sx + 3, iy - 26, ex, ey], fill=(46, 130, 64), width=2)
    # seismic zigzag under the island
    pts = []
    for i in range(11):
        px = x + 10 + i * (w - 20) / 10
        amp = (h * 0.14) * (1 - abs(i - 5) / 6)
        py = y + h * 0.86 + (amp if i % 2 else -amp)
        pts.append((px, py))
    d.line(pts, fill=(255, 200, 90), width=3)
    # epicentre star
    ex, ey = ix, y + h * 0.86
    for a in range(0, 360, 45):
        d.line([ex, ey, ex + 9 * math.cos(math.radians(a)), ey + 9 * math.sin(math.radians(a))], fill=(255, 120, 60), width=2)
    # sun
    d.ellipse([x + w * 0.82, y + 6, x + w * 0.82 + 20, y + 26], fill=(255, 190, 70))


def sc_f1(d, x, y, w, h):
    sky(d, x, y, w, h, (16, 24, 52), (70, 90, 140))
    # track + floodlights
    d.rectangle([x, y + h * 0.7, x + w, y + h], fill=(34, 36, 44))
    d.line([x, y + h * 0.82, x + w, y + h * 0.82], fill=(240, 240, 244), width=2)
    for i in range(3):
        lx = x + 20 + i * (w * 0.36)
        d.line([lx, y + h * 0.7, lx, y + h * 0.3], fill=(200, 205, 214), width=2)
        d.ellipse([lx - 7, y + h * 0.24, lx + 7, y + h * 0.32], fill=(255, 240, 190))
    # pole-sitter's car in Red Bull navy
    cx, cy = x + w * 0.4, y + h * 0.66
    d.polygon([(cx - 44, cy), (cx - 16, cy - 9), (cx + 8, cy - 12), (cx + 30, cy - 5), (cx + 46, cy)], fill=(30, 42, 96))
    d.polygon([(cx - 44, cy), (cx - 50, cy - 12), (cx - 36, cy - 12), (cx - 34, cy)], fill=(178, 34, 34))
    d.ellipse([cx - 34, cy - 4, cx - 18, cy + 12], fill=(16, 18, 24))
    d.ellipse([cx + 20, cy - 4, cx + 36, cy + 12], fill=(16, 18, 24))
    # P1 board
    d.rectangle([x + w * 0.06, y + 4, x + w * 0.06 + 26, y + 18], fill=GOLD)
    d.text((x + w * 0.06 + 5, y + 6), "P1", font=font(SANSB, 10), fill=(40, 32, 10))
    # marina towers
    for i in range(3):
        bx = x + w * 0.72 + i * 14
        d.rectangle([bx, y + h * 0.34, bx + 9, y + h * 0.7], fill=(40, 52, 80))
        d.rectangle([bx + 2, y + h * 0.4, bx + 6, y + h * 0.46], fill=(255, 210, 120))


def sc_cricket(d, x, y, w, h):
    sky(d, x, y, w, h, (24, 34, 70), (90, 110, 160))
    # oval + pitch
    d.ellipse([x + 8, y + h * 0.32, x + w - 8, y + h - 2], fill=(46, 140, 76))
    d.rectangle([x + w * 0.44, y + h * 0.52, x + w * 0.56, y + h * 0.86], fill=(226, 206, 160))
    # floodlight pylons
    for px in (x + w * 0.12, x + w * 0.88):
        d.line([px, y + h * 0.55, px, y + h * 0.18], fill=(210, 214, 220), width=2)
        d.rectangle([px - 9, y + h * 0.1, px + 9, y + h * 0.19], fill=(255, 244, 200))
    # batter silhouette
    bx, by = x + w * 0.5, y + h * 0.66
    d.ellipse([bx - 4, by - 22, bx + 4, by - 14], fill=(20, 24, 36))
    d.rectangle([bx - 4, by - 14, bx + 4, by], fill=(20, 24, 36))
    d.line([bx + 4, by - 12, bx + 18, by + 2], fill=(20, 24, 36), width=3)
    d.ellipse([bx + 20, by - 16, bx + 26, by - 10], fill=(255, 255, 255))
    # trophy lifted
    tx, ty = x + w * 0.8, y + h * 0.56
    d.polygon([(tx - 10, ty), (tx + 10, ty), (tx + 6, ty + 12), (tx - 6, ty + 12)], fill=GOLD)
    d.line([tx, ty + 12, tx, ty + 18], fill=GOLD, width=3)
    d.line([tx - 7, ty + 18, tx + 7, ty + 18], fill=GOLD, width=3)
    for a in (-40, -15, 10, 35):
        ex = tx + 16 * math.cos(math.radians(a - 90))
        ey = ty - 4 + 12 * math.sin(math.radians(a - 90))
        d.line([tx, ty - 2, ex, ey], fill=(255, 220, 120), width=1)


def sc_venezuela(d, x, y, w, h):
    sky(d, x, y, w, h, (255, 220, 150), (255, 244, 214))
    # basilica
    bx = x + w * 0.5
    base = y + h * 0.86
    d.rectangle([bx - 52, base - h * 0.34, bx + 52, base], fill=(246, 240, 226))
    d.polygon([(bx - 58, base - h * 0.34), (bx, base - h * 0.52), (bx + 58, base - h * 0.34)], fill=(150, 60, 50))
    for sx in (-38, 38):
        d.rectangle([bx + sx - 9, base - h * 0.56, bx + sx + 9, base], fill=(240, 232, 214))
        d.polygon([(bx + sx - 12, base - h * 0.56), (bx + sx, base - h * 0.72), (bx + sx + 12, base - h * 0.56)], fill=(150, 60, 50))
    d.rectangle([bx - 10, base - h * 0.22, bx + 10, base], fill=(90, 66, 48))
    # crowd dots
    for i in range(14):
        px = x + 8 + i * (w - 16) / 13
        py = y + h * 0.84 + (i % 2) * 3
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=[(178, 34, 34), (20, 48, 92), (201, 148, 38), (18, 110, 110)][i % 4])
    # flag stripes
    fx, fy = x + w * 0.1, y + 8
    d.line([fx, fy, fx, fy + 26], fill=(90, 90, 96), width=2)
    d.rectangle([fx, fy, fx + 26, fy + 5], fill=(247, 209, 23))
    d.rectangle([fx, fy + 5, fx + 26, fy + 10], fill=(0, 36, 125))
    d.rectangle([fx, fy + 10, fx + 26, fy + 15], fill=(206, 17, 38))


def sc_snooker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 70, 44))
    d.rectangle([x + 8, y + 8, x + w - 8, y + h - 8], fill=(34, 122, 70))
    # pockets
    for px, py in [(x + 12, y + 12), (x + w - 12, y + 12), (x + 12, y + h - 12), (x + w - 12, y + h - 12), (x + w / 2, y + 10), (x + w / 2, y + h - 10)]:
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(12, 14, 18))
    # balls
    balls = [(0.3, 0.4, (255, 255, 255)), (0.52, 0.55, (200, 30, 30)), (0.62, 0.45, (20, 20, 24)),
             (0.44, 0.66, (240, 200, 40)), (0.7, 0.62, (40, 80, 200)), (0.58, 0.3, (240, 120, 160))]
    for fx, fy, c in balls:
        px, py = x + w * fx, y + h * fy
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=c)
    # cue
    d.line([x + w * 0.14, y + h * 0.3, x + w * 0.28, y + h * 0.38], fill=(226, 199, 148), width=3)
    # lamp
    d.polygon([(x + w * 0.42, y + 2), (x + w * 0.58, y + 2), (x + w * 0.54, y + 12), (x + w * 0.46, y + 12)], fill=(255, 240, 190))


def sc_knesset(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 224))
    # seat bars with labels inside; red line at 61 (badge sits above the bars)
    bars = [("NETANYAHU 53", 53, (20, 48, 92)), ("EISENKOT 48", 48, (178, 34, 34)), ("ARAB 19", 19, (18, 110, 110))]
    f = font(SANSB, 7)
    maxv = 70
    x0 = x + 8
    bw_max = w - 16
    for i, (lab, v, c) in enumerate(bars):
        by = y + 21 + i * 6
        bw = bw_max * v / maxv
        d.rectangle([x0, by, x0 + bw, by + 6], fill=c)
        d.text((x0 + 4, by + 0.5), lab, font=f, fill=WHITE)
    lx = x0 + bw_max * 61 / maxv
    d.line([lx, y + 20, lx, y + h - 2], fill=DRED, width=2)
    d.text((lx + 3, y + 20), "61", font=font(SANSB, 8), fill=DRED)


def sc_falcon(d, x, y, w, h):
    sky(d, x, y, w, h, (20, 30, 66), (84, 106, 156))
    # coast
    d.polygon([(x, y + h), (x, y + h * 0.7), (x + w * 0.6, y + h * 0.78), (x + w, y + h * 0.86), (x + w, y + h)], fill=(52, 96, 140))
    # rocket + flame
    rx = x + w * 0.42
    top = y + h * 0.08
    d.polygon([(rx - 6, top + 16), (rx, top), (rx + 6, top + 16), (rx + 6, top + h * 0.5), (rx - 6, top + h * 0.5)], fill=(244, 244, 248))
    d.polygon([(rx - 5, top + h * 0.5), (rx + 5, top + h * 0.5), (rx, top + h * 0.72)], fill=(255, 150, 60))
    d.ellipse([rx - 14, top + h * 0.5, rx + 14, top + h * 0.66], fill=(255, 200, 120))
    # smoke column
    for i in range(5):
        py = top + h * 0.6 + i * h * 0.04
        r = 5 + i * 2
        d.ellipse([rx - r, py - r * 0.6, rx + r, py + r * 0.6], fill=(210, 214, 222))
    # pad tower
    d.rectangle([rx + 16, top + h * 0.2, rx + 20, top + h * 0.62], fill=(120, 126, 138))
    d.line([rx + 18, top + h * 0.3, rx + 6, top + h * 0.3], fill=(120, 126, 138), width=2)
    # stars
    for i in range(9):
        sx = x + 10 + i * w / 9
        sy = y + 6 + (i % 4) * 5
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(230, 236, 250))


# ------------------------------------------------------------------ cards

BIG = [
    dict(n=1, place="HORMUZ · WAR", status="CONFIRMED", badge="PILOT RESCUED",
         scene=sc_f16,
         title="US F-16 down at Hormuz; pilot saved, Iran claims kill",
         body="The jet fell near the strait Friday night US time — Saturday in Iran. A drone boat saved the pilot, this war's second such rescue. Iran claims a SAM kill; US leans shootdown.",
         why="Uncrewed rescue is a proven war tool — a claimed shootdown lifts the ladder.",
         source="AP · Reuters · WSJ"),
    dict(n=2, place="GAMBIA · ELECTION", status="CONFIRMED", badge="POLLS CLOSED",
         scene=sc_gambia,
         title="Gambia polls close; marble count under way",
         body="Polls closed at 17:00 GMT after a high-turnout marble vote; counting at 1,773 stations is by hand, results due Sunday night. November survey: Barrow 37.9%, Darboe 24.2%.",
         why="A third-term bid decided by plurality, with no runoff, tests whether Gambia's post-Jammeh transition holds.",
         source="Reuters · IEC"),
    dict(n=3, place="KYIV · WAR", status="CONFIRMED", badge="5 HURT",
         scene=sc_kyiv,
         title="Five hurt as Kyiv hit again in second wave",
         body="Renewed strikes Saturday morning wounded five in Kyiv, four hospitalized — a second wave after Friday's deadly attack; alerts covered all 50 regions.",
         why="Back-to-back ballistic nights on the capital mark a winter escalation.",
         source="Klitschko · DSNS · Reuters"),
]

SMALL = [
    dict(n=4, place="REKO DIQ · SIEGE", status="CONFIRMED", badge="SIEGE OVER",
         scene=sc_mine,
         title="Reko Diq siege ends: eight hostages killed",
         body="SSG freed 1,000+ workers Saturday night and killed all seven attackers — eight hostages were murdered first.",
         source="ISPR · AP · Reuters"),
    dict(n=5, place="FORT HOOD", status="CONFIRMED", badge="EXECUTED",
         scene=sc_hasan,
         title="Hasan executed by firing squad at Fort Hood",
         body="Pronounced dead 19:17 UTC, shot by 14 volunteer soldiers — first US military execution since 1961.",
         source="US Army · AP"),
    dict(n=6, place="GLOBAL · CRYPTO", status="CONFIRMED", badge="−13.8% · $41.4K",
         scene=sc_btc,
         title="Bitcoin crashes to $40.8K, lowest since 2024",
         body="BTC hit $40,833 intraday, $41,400 at 13:05 UTC — down 13.8% (Reuters). $4.3B liquidated in 24h; Ether $1,284.",
         source="Reuters · Finnhub"),
    dict(n=7, place="FIJI · DISASTER", status="OFFICIAL", badge="M6.4",
         scene=sc_fiji,
         title="M6.4 quake strikes south of Fiji",
         body="A magnitude-6.4 quake struck south of Fiji on Saturday (USGS). No tsunami threat.",
         source="USGS"),
    dict(n=8, place="ABU DHABI · F1", status="CONFIRMED", badge="MAIDEN POLE",
         scene=sc_f1,
         title="Hadjar takes maiden pole in Abu Dhabi finale",
         body="Hadjar beat champion Antonelli to a first F1 pole, 1:23.956 — first Red Bull pole not by Verstappen since 2023.",
         source="F1 · RacingNews365"),
    dict(n=9, place="SYDNEY · CRICKET", status="CONFIRMED", badge="1 WICKET",
         scene=sc_cricket,
         title="One-wicket win gives Sixers third WBBL title",
         body="124/9 beat 123/9 with a ball to spare. Gardner (3-15, 40) was player of match and series — a WBBL first.",
         source="AAP · ESPNcricinfo"),
    dict(n=10, place="GUANARE · POLITICS", status="REPORTED", badge="FIRST RALLY",
         scene=sc_venezuela,
         title="González joins Machado at Coromoto pilgrimage",
         body="Opposition leaders rally together Saturday, first mass gathering since González returned Thursday.",
         source="Reuters · EFE"),
    dict(n=11, place="YORK · SNOOKER", status="CONFIRMED", badge="FINAL SET",
         scene=sc_snooker,
         title="Trump and Wu set up UK final; Wu takes No.1",
         body="Trump beat Chang 6-4 from 4-3 down; Wu beat Zhang 6-4 to become world No.1. They meet in Sunday's final.",
         source="WST · Sky Sports"),
    dict(n=12, place="ISRAEL · POLITICS", status="REPORTED", badge="DEADLINE SUN", badge_top=True,
         scene=sc_knesset,
         title="Eisenkot races Sunday deadline on government",
         body="Netanyahu 53, Eisenkot 48, Arab parties 19 — 61 needed. UTJ (7 seats) holds the balance.",
         source="Times of Israel"),
    dict(n=13, place="VANDENBERG", status="CONFIRMED", badge="LIFTOFF 21:00",
         scene=sc_falcon,
         title="Falcon 9 lifts NRO spy constellation batch",
         body="NROL-132 lifted off 21:00 UTC — 16th batch of the NRO's spy constellation. Booster's 21st flight.",
         source="SpaceX · NRO"),
]


def card_header(d, x, y, w, card):
    f = font(SANSB, 8.5)
    d.ellipse([x + 7, y + 5, x + 23, y + 21], fill=RED)
    num = str(card["n"])
    d.text((x + 15 - tw(d, num, font(SANSB, 10)) / 2, y + 7), num, font=font(SANSB, 10), fill=WHITE)
    d.text((x + 28, y + 7), card["place"], font=f, fill=NAVY)
    sw = tw(d, card["status"], font(SANSB, 7.5)) + 8
    status_chip(d, x + w - sw - 7, y + 6, card["status"])


def big_card(d, x, y, w, h, card):
    d.rounded_rectangle([x, y, x + w, y + h], 7, fill=WHITE, outline=LINE, width=1)
    card_header(d, x, y, w, card)
    sy = y + 26
    card["scene"](d, x + 7, sy, w - 14, 74)
    d.rectangle([x + 7, sy, x + w - 7, sy + 74], outline=LINE, width=1)
    badge(d, x + 12, sy + 52, card["badge"])
    ty = draw_wrap(d, x + 9, sy + 80, card["title"], font(SERIF, 15.5), INK, w - 18, 18, 2)
    by = draw_wrap(d, x + 9, ty + 2, card["body"], font(SANS, 9.8), (52, 55, 62), w - 18, 12.5, 3)
    d.text((x + 9, by + 3), "WHY IT MATTERS", font=font(SANSB, 8), fill=DRED)
    draw_wrap(d, x + 9, by + 14, card["why"], font(SANS, 8.8), (52, 55, 62), w - 18, 10.5, 2)
    d.line([x + 9, y + h - 20, x + w - 9, y + h - 20], fill=LINE, width=1)
    d.text((x + 9, y + h - 16), card["source"], font=font(SANS, 8.5), fill=GREY)
    d.text((x + w - 9 - tw(d, "SAT 5 DEC", font(SANSB, 8)), y + h - 16), "SAT 5 DEC", font=font(SANSB, 8), fill=GREY)


def small_card(d, x, y, w, h, card):
    d.rounded_rectangle([x, y, x + w, y + h], 7, fill=WHITE, outline=LINE, width=1)
    card_header(d, x, y, w, card)
    sy = y + 26
    card["scene"](d, x + 6, sy, w - 12, 40)
    d.rectangle([x + 6, sy, x + w - 6, sy + 40], outline=LINE, width=1)
    badge(d, x + 10, sy + 3 if card.get("badge_top") else sy + 21, card["badge"])
    ty = draw_wrap(d, x + 8, sy + 45, card["title"], font(SERIF, 12.5), INK, w - 16, 19, 2)
    draw_wrap(d, x + 8, ty + 2, card["body"], font(SANS, 8.8), (52, 55, 62), w - 16, 9.8, 3)
    d.line([x + 8, y + h - 18, x + w - 8, y + h - 18], fill=LINE, width=1)
    d.text((x + 8, y + h - 14), card["source"], font=font(SANS, 8), fill=GREY)


# -------------------------------------------------------------------- map

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 62), (-78, 58),
     (-65, 50), (-60, 46), (-70, 44), (-74, 40), (-76, 35), (-80, 32), (-81, 26), (-84, 30),
     (-89, 29), (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 15), (-83, 9), (-79, 9),
     (-83, 15), (-87, 21), (-90, 21), (-97, 16), (-105, 20), (-110, 24), (-114, 29),
     (-117, 33), (-122, 37), (-124, 46), (-130, 54), (-140, 60), (-152, 60), (-162, 61)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -13), (-40, -21),
     (-48, -26), (-52, -33), (-58, -39), (-65, -41), (-67, -46), (-69, -52), (-71, -54),
     (-74, -50), (-73, -44), (-72, -37), (-70, -30), (-70, -20), (-75, -15), (-79, -8),
     (-81, -4), (-80, 1), (-77, 4)],
    [(-9, 43), (-2, 44), (0, 46), (-5, 48), (-1, 50), (2, 51), (5, 53), (8, 55), (8, 57),
     (18, 56), (21, 60), (25, 60), (30, 60), (28, 66), (32, 70), (45, 68), (60, 69),
     (70, 67), (75, 62), (70, 55), (60, 51), (50, 47), (40, 47), (33, 46), (28, 45),
     (23, 40), (19, 42), (15, 44), (12, 44), (10, 44), (7, 44), (3, 43), (0, 39),
     (-2, 37), (-6, 36), (-9, 37)],
    [(-5, 50), (-3, 53), (-5, 56), (-8, 55), (-6, 52)],
    [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (35, 28), (38, 22),
     (40, 15), (43, 12), (48, 11), (51, 12), (48, 5), (41, -2), (40, -10), (36, -18),
     (33, -26), (28, -33), (20, -35), (17, -32), (14, -22), (12, -15), (13, -5),
     (9, 0), (9, 4), (4, 6), (-2, 5), (-8, 5), (-13, 8), (-17, 15), (-17, 21),
     (-16, 27), (-10, 31)],
    [(35, 28), (36, 36), (40, 41), (48, 42), (50, 45), (55, 51), (60, 55), (70, 60),
     (80, 65), (90, 68), (100, 70), (110, 72), (120, 73), (130, 72), (140, 72),
     (150, 70), (160, 69), (170, 67), (178, 65), (170, 60), (160, 55), (155, 50),
     (142, 50), (140, 40), (135, 35), (129, 33), (122, 31), (120, 25), (110, 20),
     (108, 12), (105, 8), (100, 6), (98, 10), (94, 17), (92, 22), (89, 22), (86, 20),
     (80, 13), (77, 8), (72, 20), (66, 25), (61, 25), (57, 27), (52, 28), (48, 30),
     (44, 29), (39, 21)],
    [(114, -22), (122, -17), (130, -12), (136, -15), (142, -11), (146, -19), (150, -22),
     (153, -27), (150, -37), (145, -38), (140, -38), (136, -35), (132, -32), (126, -32),
     (118, -35), (115, -34), (113, -26)],
]

# story number -> (lon, lat)
PINS = {
    1: (58.0, 27.0), 2: (-15.5, 13.5), 3: (30.5, 50.4), 4: (66.0, 29.5),
    5: (-97.7, 31.1), 6: (-30.0, 38.0), 7: (178.0, -19.0), 8: (55.5, 22.5),
    9: (151.2, -33.9), 10: (-69.8, 8.9), 11: (-1.1, 54.0), 12: (33.0, 34.0),
    13: (-120.6, 34.6),
}


def world_map(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 7, fill=(214, 230, 242), outline=LINE, width=1)
    d.text((x + 9, y + 6), "WHERE IT HAPPENED — STORY NUMBERS 1–13", font=font(SANSB, 9), fill=NAVY)
    mx, my, mw, mh = x + 6, y + 22, w - 12, h - 40

    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw, my + (85 - lat) / 145 * mh)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(196, 210, 178), outline=(150, 168, 138))
    for n, (lon, lat) in PINS.items():
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE, width=1)
        f = font(SANSB, 9)
        d.text((px - tw(d, str(n), f) / 2, py - 6), str(n), font=f, fill=WHITE)
    d.text((x + 9, y + h - 15), "6 = global markets (pin mid-Atlantic)", font=font(SANS, 8), fill=GREY)


# ------------------------------------------------------------------- also

ALSO = [
    ("INDIA · PARLIAMENT", "Winter Session Dec 21–30 announced Saturday", "PIB"),
    ("PHILIPPINES · DISASTER", "M4.5 quake off Davao Oriental 02:53; Intensity IV", "PHIVOLCS"),
    ("SOUTH KOREA · POLITICS", "Interior nominee Han reported over omitted degree", "AJP"),
    ("RIYADH · DEFENCE", "Coalition: Houthi missile intercepted, 3rd night", "SPA/Reuters"),
    ("GLOBAL · ENVIRONMENT", "World Soil Day: UN urges soil-health action", "UN/FAO"),
    ("ENGLAND · FOOTBALL", "Chelsea beat 10-man Liverpool 3-0 to go sixth", "Premier League"),
    ("ABU DHABI · MOTORSPORT", "F2 sprint: Beganovic wins; Dunne leads Tsolov by 4", "FIA F2"),
    ("ASIA · MARKETS", "Chip week: Kospi +6.6% on week, Friday −5.0%", "AJP"),
    ("GLOBAL · CRYPTO", "Ether $1,284 at 16:15 UTC in Bitcoin rout", "AltVerdict"),
    ("HORMUZ · SHIPPING", "Tanker explodes during ship-to-ship transfer", "IRNA"),
    ("HORMUZ · WAR", "NYT: Iran hit 15 US-escorted ships in two weeks", "AJP"),
    ("INDIA · SECURITY", "Modi at DGP/IGP conference, IISER Tirupati", "PTI"),
    ("YEMEN · WAR", "Coalition strikes reported on Al-Bayda telecom sites", "Local media"),
    ("INDIA · ELECTIONS", "Special voter camps open today, 173,730 stations", "PTI"),
    ("JERUSALEM · POLITICS", "UTJ rabbis weigh Eisenkot offer; answer by Sunday", "ToI"),
    ("SNOOKER · WORLD NO.1", "Wu Yize becomes world No.1, passing Zhao Xintong", "WST"),
    ("GLOBAL · CRYPTO", "$4.3B liquidated in 24h; Fear & Greed at 9", "CoinGlass"),
    ("SNOOKER · FAIR PLAY", "Murphy called a foul on himself in QF loss", "TNT"),
]


def also_block(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 7, fill=WHITE, outline=LINE, width=1)
    d.text((x + 9, y + 6), "ALSO TODAY — 18 MORE, EACH FIRST REPORTED SAT 5 DEC", font=font(SANSB, 9.5), fill=NAVY)
    colw = (w - 24) / 2
    f_place = font(SANSB, 7.8)
    f_text = font(SANS, 7.8)
    f_src = font(SANS, 7.2)
    for i, (place, text, src) in enumerate(ALSO):
        col = 0 if i < 9 else 1
        row = i if i < 9 else i - 9
        cx = x + 9 + col * (colw + 6)
        cy = y + 23 + row * ((h - 27) / 9)
        d.text((cx, cy), place, font=f_place, fill=DRED)
        src_w = tw(d, src, f_src)
        d.text((cx + colw - src_w, cy + 1), src, font=f_src, fill=GREY)
        d.text((cx, cy + 8.5), text, font=f_text, fill=(52, 55, 62))


# ------------------------------------------------------------- date check

DATE_CHECK = (
    "EARLIER — NOT COUNTED:  Fri 4 Dec: Bolton jailed · Sarov toll 5 (Thu eve, revealed Fri) · Papua toll 62 · Tunisia boat 23 dead · "
    "Tesla China rollout · King Charles AI principles · Cuba leaflet flight · Kyiv Friday toll (2 dead, 11–12 hurt) · "
    "Gardner award · Modi Tirupati rally · Glassnode losses · Nikkei −2.7% · Reko Diq first blast (Fri 22:45 PKT; siege + rescue Sat).  "
    "Thu 3 Dec: González return · India quota bills passed.  Sudan Blue Nile: Nov 25–Dec 4.\n"
    "FUTURE — NOT COUNTED:  Sun 6 Dec: Gambia results · F1 race · F2 feature race · Eisenkot deadline · snooker final · WBBL reserve day.  "
    "Later: OneWeb 21 (7 Dec) · Fed decision (9 Dec) · Huang hearing (10 Dec).\n"
    "HOUR NOT PROVEN — NOT COUNTED:  Gaza shelling single-source report · Okinawa off-base rules report · Starship Flight 16 date · "
    "recycled Nov 28 drone tallies (141/162, 1,246 downed).  "
    "HORMUZ: the F-16 fell Fri night US time = Sat in Iran; counted for 5 Dec under “any time zone”."
)

HOW_SURE = (
    "HOW SURE:  OFFICIAL authority/data · CONFIRMED 2+ outlets or live feeds · REPORTED single outlet/monitor · CLAIM one side, unverified.  "
    "Final edition: every scheduled event of 5 Dec had finished.  Prices: Reuters 13:05 UTC, Finnhub."
)


def date_check(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 7, fill=(252, 240, 238), outline=DRED, width=1)
    d.text((x + 9, y + 5), "DATE CHECK — ONLY 5 DECEMBER COUNTS", font=font(SANSB, 10), fill=DRED)
    ty = y + 20
    for para in DATE_CHECK.split("\n"):
        ty = draw_wrap(d, x + 9, ty, para, font(SANS, 8.1), (66, 40, 40), w - 18, 10)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    header(d)
    numbers_band(d)
    # big cards
    bw = (W - 36 - 16) / 3
    for i, card in enumerate(BIG):
        big_card(d, 18 + i * (bw + 8), 176, bw, 232, card)
    # small cards: two rows of five
    sw = (W - 36 - 32) / 5
    for i, card in enumerate(SMALL[:5]):
        small_card(d, 18 + i * (sw + 8), 414, sw, 162, card)
    for i, card in enumerate(SMALL[5:]):
        small_card(d, 18 + i * (sw + 8), 582, sw, 162, card)
    # bottom: map + also
    world_map(d, 18, 750, 330, 178)
    also_block(d, 356, 750, W - 356 - 18, 178)
    # date check + footer
    date_check(d, 18, 934, W - 36, 66)
    draw_wrap(d, 18, 1005, HOW_SURE, font(SANS, 8), GREY, W - 36, 10)
    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
