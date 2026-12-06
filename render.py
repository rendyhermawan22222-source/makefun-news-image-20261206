#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 news front page (1024x1024) — v2,
NIGHT PRESS evening edition.

Draws a dense newspaper front page with Pillow only. All layout, text and
artwork are drawn in code; no photos are used. Output: entry.png next to
this file. Rendering is deterministic: same input, same bytes.

37 verified stories, every one first reported on Sunday 6 December 2026:
3 lead cards + 10 more cards + 24 one-liners. 12 regions, 21 fields,
13 drawn scenes. Date-check box lists the big 2-5 Dec stories left out.

v2 changes vs v1 (morning edition): night-press palette; F1 Abu Dhabi
finale added (Norris world champion by 2 points, Verstappen wins the
race); Gambia count updated to 50.3% with 22% of polls counted; Eisenkot
now plans to tell Herzog tonight he has a government; chess Game 10
under way; Machado convoy moved to the ALSO list.
"""

import math
import os
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")
OUT_PATH = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

# ---- palette (night press: deep navy paper, gold + bright-red accents) ----
CREAM = (12, 20, 40)
PAPER = (26, 38, 68)
NAVY = (15, 27, 56)
NAVY2 = (30, 50, 95)
RED = (176, 32, 32)
BRIGHTRED = (235, 95, 75)
DARKRED = (126, 18, 18)
GOLD = (214, 176, 58)
INK = (240, 236, 224)
GREY = (168, 172, 182)
LINE = (120, 130, 160)
PANEL2 = (44, 58, 94)
DECK = (205, 208, 216)
MAPBG = (233, 227, 206)
MAPINK = (26, 26, 26)
MAPNAVY = (15, 27, 56)
MAPGREY = (96, 92, 82)
TAN = (224, 207, 166)
TAN2 = (206, 187, 140)
BLUE = (52, 96, 168)
TEAL = (32, 128, 128)
GREEN = (46, 125, 50)
SKY = (178, 205, 228)
SEA = (140, 178, 205)
ORANGE = (200, 90, 20)
PURPLE = (120, 40, 90)


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap_text(text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, fnt, fill, leading=None, max_lines=None):
    if leading is None:
        leading = int(fnt.size * 1.18)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def badge(d, x, y, label, fg, bg):
    fnt = SANS_B(8)
    pad = 4
    w = int(fnt.getlength(label)) + pad * 2
    h = 13
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=bg)
    d.text((x + pad, y + 2), label, font=fnt, fill=fg)
    return x + w


def num_disc(d, cx, cy, n, r=11, fill=RED, fg=(255, 255, 255)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill,
              outline=(255, 255, 255), width=1)
    fnt = SANS_B(11)
    tw = fnt.getlength(str(n))
    d.text((cx - tw / 2, cy - 8), str(n), font=fnt, fill=fg)


def big_on_scene(d, x, y, text, size=20, fill=(255, 255, 255)):
    fnt = SANS_B(size)
    d.text((x, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- scenes
# Each scene draws one fact into a (w x h) box. Lead scenes are dark so
# the white big number overlaid by draw_lead stays legible.

def sc_hasan(d, x, y, w, h):
    """Clock at 1:17 + 13 gold stars: the execution, 13 victims, 65 years."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    d.rectangle([x, y, x + w, y + 2], fill=GOLD)
    # clock face, right side
    cx, cy, r = x + w - 42, y + h // 2 - 2, 19
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 236, 220),
              outline=GOLD, width=2)
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        d.line([cx + 15 * math.sin(a), cy - 15 * math.cos(a),
                cx + 17 * math.sin(a), cy - 17 * math.cos(a)],
               fill=NAVY, width=1)
    # hands: 1:17 -> hour ~39 deg, minute 102 deg from 12
    ha = math.radians(39)
    d.line([cx, cy, cx + 10 * math.sin(ha), cy - 10 * math.cos(ha)],
           fill=NAVY, width=2)
    ma = math.radians(102)
    d.line([cx, cy, cx + 15 * math.sin(ma), cy - 15 * math.cos(ma)],
           fill=RED, width=2)
    d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=NAVY)
    d.text((cx - 8, cy + r + 1), "1:17", font=SANS_B(7), fill=(255, 255, 255))
    # 13 gold stars along the bottom = the 13 killed at Fort Hood
    for i in range(13):
        sx = x + 12 + i * 13
        sy = y + h - 9
        d.text((sx, sy), "*", font=SANS_B(9), fill=GOLD)


def sc_hormuz(d, x, y, w, h):
    """Five tankers on fire + mini bar chart of strait traffic."""
    d.rectangle([x, y, x + w, y + h], fill=(18, 58, 84))
    # sea
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(10, 40, 62))
    # five tanker silhouettes with flames, low on the scene (below the
    # big "5 TANKERS" text drawn over it by draw_lead)
    for i in range(5):
        tx = x + 10 + i * 34
        ty = y + h - 12
        d.rectangle([tx, ty, tx + 28, ty + 10], fill=(30, 30, 34))
        d.rectangle([tx + 20, ty - 7, tx + 28, ty], fill=(30, 30, 34))
        fx = tx + 12
        d.polygon([(fx - 5, ty), (fx, ty - 8), (fx + 5, ty)],
                  fill=(240, 140, 30))
        d.polygon([(fx - 3, ty), (fx, ty - 5), (fx + 3, ty)],
                  fill=(250, 210, 80))
    # mini bar chart, right side: share of normal traffic (AIS, 2 Dec)
    cx0 = x + w - 118
    d.text((cx0, y + 3), "STRAIT TRAFFIC", font=SANS_B(7), fill=(255, 255, 255))
    bars = [("HORMUZ", 40, (240, 140, 30)), ("BAB EL-MANDEB", 113, TEAL),
            ("SUEZ", 108, (120, 170, 220))]
    by = y + 14
    for label, val, col in bars:
        d.text((cx0, by), label, font=SANS(6), fill=(220, 220, 220))
        d.rectangle([cx0, by + 7, cx0 + val * 0.55, by + 11], fill=col)
        d.text((cx0 + val * 0.55 + 2, by + 6), f"{val}%",
               font=SANS_B(6), fill=(255, 255, 255))
        by += 14


def sc_gaza(d, x, y, w, h):
    """Gaza skyline + one strike burst: the overnight hit."""
    d.rectangle([x, y, x + w, y + h], fill=(64, 28, 24))
    # skyline silhouettes
    for bx, bw, bh in [(8, 26, 26), (40, 18, 34), (64, 30, 20), (100, 20, 30),
                       (126, 26, 24), (158, 22, 32), (186, 28, 22)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(30, 14, 12))
        d.rectangle([x + bx + 4, y + h - bh - 6, x + bx + bw - 4, y + h - bh],
                    fill=(30, 14, 12))
    # strike burst, lower right (clear of the "ISRAEL SAYS" tag at top)
    bx, by = x + w - 70, y + 34
    for r, col in [(16, (250, 210, 80)), (11, (240, 140, 30)), (6, (255, 240, 200))]:
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=col)
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([bx + 16 * math.cos(a), by + 16 * math.sin(a),
                bx + 24 * math.cos(a), by + 24 * math.sin(a)],
               fill=(250, 210, 80), width=2)
    d.text((x + w - 30, y + h - 12), "4+", font=SANS_B(9), fill=(255, 255, 255))


def sc_mine(d, x, y, w, h):
    """Terraced copper-gold pit + three flags + 8."""
    d.rectangle([x, y, x + w, y + h], fill=(196, 164, 120))
    # terraces
    for i, (tx0, tx1, ty) in enumerate([(0, 96, 8), (10, 86, 16), (20, 76, 24)]):
        d.polygon([(x + tx0, y + ty), (x + tx1, y + ty), (x + tx1 - 8, y + h),
                   (x + tx0 + 8, y + h)], fill=(170 - i * 18, 132 - i * 14, 88 - i * 10))
    d.ellipse([x + 38, y + h - 8, x + 58, y + h - 2], fill=(60, 50, 40))
    # three small flags: Australia, South Africa, Pakistan (bottom row)
    fx = x + 104
    fy = y + h - 13
    d.rectangle([fx, fy, fx + 18, fy + 10], fill=(20, 40, 110))
    d.text((fx + 3, fy + 1), "*", font=SANS_B(7), fill=(255, 255, 255))
    d.rectangle([fx + 22, fy, fx + 40, fy + 10], fill=(0, 122, 61))
    d.rectangle([fx + 22, fy + 3, fx + 40, fy + 6], fill=(255, 210, 0))
    d.rectangle([fx + 44, fy, fx + 62, fy + 10], fill=(0, 102, 51))
    d.ellipse([fx + 48, fy + 2, fx + 56, fy + 8], fill=(255, 255, 255))
    big_on_scene(d, x + w - 24, y + h - 14, "8", size=13)


def sc_dam(d, x, y, w, h):
    """Kaniv dam wall + water + missile arcs + 12."""
    d.rectangle([x, y, x + w, y + h], fill=(120, 150, 180))
    # missile arcs (kept clear of the badge zone at top-right)
    for ax in (8, 36, 64):
        d.arc([x + ax, y - 8, x + ax + 40, y + 22], start=200, end=340,
              fill=RED, width=2)
        d.ellipse([x + ax + 36, y + 10, x + ax + 42, y + 16], fill=RED)
    # dam wall
    d.polygon([(x + 10, y + 18), (x + w - 60, y + 18), (x + w - 66, y + h),
               (x + 16, y + h)], fill=(150, 150, 145))
    for i in range(5):
        d.line([x + 22 + i * 24, y + 20, x + 26 + i * 24, y + h - 2],
               fill=(110, 110, 105), width=1)
    # water below
    d.rectangle([x, y + h - 7, x + w, y + h], fill=(40, 90, 140))
    for wx in range(4, w - 8, 18):
        d.arc([x + wx, y + h - 9, x + wx + 12, y + h - 1], start=180, end=360,
              fill=(180, 210, 235), width=1)
    big_on_scene(d, x + w - 30, y + h - 14, "12", size=13)


def sc_gambia(d, x, y, w, h):
    """Marble drum + pouring marbles + 49%."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 170))
    # drum
    d.ellipse([x + 12, y + 4, x + 52, y + 12], fill=(150, 100, 50))
    d.rectangle([x + 12, y + 8, x + 52, y + h - 8], fill=(120, 78, 38))
    d.ellipse([x + 12, y + h - 12, x + 52, y + h - 4], fill=(90, 58, 28))
    d.rectangle([x + 28, y + 2, x + 36, y + 6], fill=(60, 60, 60))
    # pouring marbles
    for i, (mx, my, col) in enumerate([(62, 12, GREEN), (70, 18, BLUE),
                                       (78, 24, RED), (86, 28, GREEN)]):
        d.ellipse([x + mx - 3, y + my - 3, x + mx + 3, y + my + 3], fill=col,
                  outline=(255, 255, 255), width=1)
    # counting tray
    d.rectangle([x + 92, y + h - 12, x + 140, y + h - 6], fill=(200, 180, 140),
                outline=(120, 100, 70), width=1)
    for i, col in enumerate([GREEN, GREEN, BLUE, RED, GREEN]):
        d.ellipse([x + 96 + i * 8, y + h - 18, x + 102 + i * 8, y + h - 12],
                  fill=col, outline=(255, 255, 255), width=1)
    big_on_scene(d, x + w - 62, y + h - 14, "50.3%", size=13, fill=NAVY)


def sc_knesset(d, x, y, w, h):
    """Knesset dome + deadline clock + TODAY."""
    d.rectangle([x, y, x + w, y + h], fill=(168, 196, 220))
    # dome building
    d.rectangle([x + 12, y + 16, x + 78, y + h - 4], fill=(240, 236, 220),
                outline=(120, 110, 90), width=1)
    d.pieslice([x + 30, y + 2, x + 60, y + 22], start=180, end=360,
               fill=(240, 236, 220), outline=(120, 110, 90), width=1)
    for cx in (24, 40, 56, 68):
        d.rectangle([x + cx, y + 20, x + cx + 5, y + h - 8], fill=(150, 140, 110))
    # clock, centre (clear of the badge zone at top-right)
    cx, cy, r = x + 95, y + h // 2, 11
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=NAVY, width=1)
    d.line([cx, cy, cx, cy - 7], fill=NAVY, width=1)
    d.line([cx, cy, cx + 6, cy + 2], fill=RED, width=1)
    big_on_scene(d, x + w - 62, y + h - 14, "TODAY", size=11, fill=NAVY)


def sc_boat(d, x, y, w, h):
    """Small boat on waves + ~200."""
    d.rectangle([x, y, x + w, y + h], fill=(40, 110, 160))
    # waves
    for wy in (h - 8, h - 4):
        for wx in range(0, w - 10, 22):
            d.arc([x + wx, y + wy, x + wx + 14, y + wy + 8], start=180, end=360,
                  fill=(180, 220, 240), width=1)
    # boat hull + people
    d.polygon([(x + 18, y + 16), (x + 78, y + 16), (x + 70, y + 26),
               (x + 26, y + 26)], fill=(60, 40, 26))
    for px in (30, 40, 50, 60, 68):
        d.ellipse([x + px, y + 9, x + px + 5, y + 14], fill=(240, 220, 190))
    d.line([x + 48, y + 16, x + 48, y + 4], fill=(90, 70, 50), width=2)
    d.polygon([(x + 48, y + 4), (x + 48, y + 13), (x + 62, y + 13)],
              fill=(240, 236, 220))
    big_on_scene(d, x + w - 56, y + h - 14, "≈200", size=13)


def sc_shark(d, x, y, w, h):
    """Wave + shark fin + 1."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 90, 130))
    d.rectangle([x, y, x + w, y + 8], fill=(140, 200, 230))
    # wave arcs
    for wx in range(0, w - 10, 26):
        d.arc([x + wx, y + h - 12, x + wx + 18, y + h - 2], start=180, end=360,
              fill=(200, 230, 245), width=2)
    # fin (kept clear of the badge zone at top-right)
    d.polygon([(x + 58, y + h - 8), (x + 72, y + 6), (x + 88, y + h - 8)],
              fill=(90, 100, 110), outline=(60, 70, 80), width=1)
    d.polygon([(x + 88, y + h - 8), (x + 98, y + 16), (x + 106, y + h - 8)],
              fill=(90, 100, 110))
    big_on_scene(d, x + w - 22, y + h - 14, "1", size=13)


def sc_phone(d, x, y, w, h):
    """Phone + padlock + 1.5M."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    # phone
    d.rounded_rectangle([x + 16, y + 3, x + 52, y + h - 3], radius=4,
                        fill=(30, 30, 36))
    d.rectangle([x + 20, y + 7, x + 48, y + h - 9], fill=(120, 180, 220))
    d.line([x + 28, y + 12, x + 40, y + 12], fill=(255, 255, 255), width=1)
    d.line([x + 24, y + 17, x + 44, y + 17], fill=(255, 255, 255), width=1)
    # padlock over the phone
    lx, ly = x + 56, y + 12
    d.arc([lx, ly, lx + 14, ly + 12], start=180, end=360, fill=RED, width=2)
    d.rectangle([lx - 2, ly + 10, lx + 16, ly + 24], fill=RED)
    d.ellipse([lx + 4, ly + 15, lx + 10, ly + 21], fill=(255, 255, 255))
    big_on_scene(d, x + w - 56, y + h - 14, "1.5M", size=13, fill=NAVY)


def sc_passport(d, x, y, w, h):
    """Passport + red ½ stamp."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 50, 95))
    # passport booklet
    d.rectangle([x + 14, y + 4, x + 62, y + h - 4], fill=(126, 18, 18),
                outline=GOLD, width=1)
    d.ellipse([x + 30, y + 8, x + 46, y + 24], fill=GOLD)
    d.line([x + 22, y + 27, x + 54, y + 27], fill=GOLD, width=1)
    d.line([x + 26, y + 30, x + 50, y + 30], fill=(200, 170, 120), width=1)
    # stamp circle
    cx, cy, r = x + 92, y + h // 2, 12
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 120, 120), width=2)
    d.text((cx - 7, cy - 8), "½", font=SANS_B(13), fill=(255, 150, 150))
    big_on_scene(d, x + w - 44, y + h - 14, "½", size=13)


def sc_tower(d, x, y, w, h):
    """Al-Faisaliah tower with its globe + crosshair + 2."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 180, 120))
    # tower
    d.polygon([(x + 34, y + h), (x + 40, y + 6), (x + 52, y + 6),
               (x + 58, y + h)], fill=(90, 80, 110))
    # globe on top
    gx, gy = x + 46, y + 12
    d.ellipse([gx - 8, gy - 8, gx + 8, gy + 8], fill=(140, 190, 220),
              outline=(60, 70, 90), width=1)
    d.line([gx - 8, gy, gx + 8, gy], fill=(60, 70, 90), width=1)
    d.ellipse([gx - 4, gy - 8, gx + 4, gy + 8], outline=(60, 70, 90), width=1)
    # second tower silhouette
    d.rectangle([x + 70, y + 16, x + 84, y + h], fill=(120, 105, 130))
    # crosshair rings around the globe
    for r in (14, 20):
        d.ellipse([gx - r, gy - r, gx + r, gy + r], outline=RED, width=1)
    d.line([gx - 24, gy, gx - 16, gy], fill=RED, width=1)
    d.line([gx + 16, gy, gx + 24, gy], fill=RED, width=1)
    big_on_scene(d, x + w - 22, y + h - 14, "2", size=13, fill=NAVY)


def sc_convoy(d, x, y, w, h):
    """Road + convoy car + thrown stones + 0 hurt."""
    d.rectangle([x, y, x + w, y + h], fill=(150, 140, 110))
    # road
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(70, 70, 72))
    for dx in range(4, w - 8, 20):
        d.line([x + dx, y + h - 7, x + dx + 10, y + h - 7], fill=(240, 220, 80),
               width=2)
    # car
    d.rounded_rectangle([x + 30, y + 12, x + 82, y + h - 12], radius=5,
                        fill=(40, 60, 120))
    d.rectangle([x + 42, y + 6, x + 70, y + 13], fill=(30, 45, 90))
    d.rectangle([x + 46, y + 8, x + 54, y + 12], fill=(160, 200, 230))
    d.rectangle([x + 58, y + 8, x + 66, y + 12], fill=(160, 200, 230))
    d.ellipse([x + 38, y + h - 14, x + 46, y + h - 6], fill=(20, 20, 20))
    d.ellipse([x + 66, y + h - 14, x + 74, y + h - 6], fill=(20, 20, 20))
    # thrown stones
    for sx, sy, sr in [(96, 8, 3), (104, 16, 2), (90, 20, 2)]:
        d.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                  fill=(90, 85, 80))
    big_on_scene(d, x + w - 22, y + h - 14, "0", size=13)
    d.text((x + w - 46, y + h - 11), "HURT", font=SANS_B(7), fill=(255, 255, 255))


def sc_f1(d, x, y, w, h):
    """Checkered flag + podium 1-2-3 + 423-421: Norris champion by 2."""
    d.rectangle([x, y, x + w, y + h], fill=(10, 16, 34))
    # checkered flag band, top-left
    for r in range(2):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([x + 4 + c * 6, y + 3 + r * 6,
                             x + 10 + c * 6, y + 9 + r * 6],
                            fill=(240, 240, 240))
    # podium bars: 2 silver left, 1 gold centre, 3 bronze right
    d.rectangle([x + 60, y + h - 12, x + 76, y + h - 2], fill=(180, 180, 190))
    d.text((x + 66, y + h - 12), "2", font=SANS_B(8), fill=NAVY)
    d.rectangle([x + 78, y + h - 18, x + 94, y + h - 2], fill=GOLD)
    d.text((x + 84, y + h - 18), "1", font=SANS_B(8), fill=NAVY)
    d.rectangle([x + 96, y + h - 9, x + 112, y + h - 2], fill=(190, 120, 60))
    d.text((x + 102, y + h - 9), "3", font=SANS_B(8), fill=(255, 255, 255))
    big_on_scene(d, x + w - 72, y + h - 14, "423–421", size=13, fill=GOLD)

# ---------------------------------------------------------------- story data
# badge text carries the confidence level AND the source (blueprint rule).

LEADS = [
    {
        "n": 1, "city": "FORT HOOD, TEXAS · JUSTICE",
        "badge": "CONFIRMED · AP", "big": "65 YEARS", "tag": "FIRST SINCE 1961",
        "head": "Firing squad ends 65-year wait",
        "deck": ("Nidal Hasan, 56, who killed 13 at Fort Hood in 2009, is "
                 "executed by a 13-member squad; the Supreme Court rejected "
                 "his last appeal 10 minutes before."),
        "why": ("First US military execution since 1961 — and the first by "
                "firing squad since 1945 — closes a 16-year legal fight."),
        "src": "AP · REUTERS · BBC — 6 DEC", "scene": sc_hasan,
        "region": "North America", "field": "Justice",
    },
    {
        "n": 2, "city": "STRAIT OF HORMUZ · ENERGY",
        "badge": "CLAIM · IRGC / UKMTO", "big": "5 TANKERS",
        "tag": "",
        "head": "Five tankers ablaze in the strait",
        "deck": ("Iran's Guards say five tankers were hit by explosions for "
                 "an 'unauthorised' route; UKMTO confirms three struck, and "
                 "an Indian tanker is hit off Fujairah."),
        "why": ("Hormuz carries the world's oil — traffic is already at 40% "
                "of normal and Brent sits at $91.63."),
        "src": "IRNA · REUTERS · UKMTO — 6 DEC", "scene": sc_hormuz,
        "region": "Middle East", "field": "Energy",
    },
    {
        "n": 3, "city": "GAZA · WAR",
        "badge": "OFFICIAL · ISRAEL PM", "big": "TOP CHIEF",
        "tag": "ISRAEL SAYS",
        "head": "Hamas military chief killed overnight",
        "deck": ("Israel says Nafez Sabih, head of the Al-Qassam Brigades in "
                 "Gaza, died in an overnight strike; al-Shifa hospital "
                 "reports at least four dead in a hit on a home."),
        "why": ("Israel calls him the highest-ranking Hamas military leader "
                "in Gaza — his death hits the group's command."),
        "src": "ISRAEL PM OFFICE · AL-SHIFA — 6 DEC", "scene": sc_gaza,
        "region": "Middle East", "field": "War",
    },
]

MIDS = [
    {
        "n": 4, "city": "YAS MARINA, ABU DHABI", "badge": "CONFIRMED · SKY SPORTS",
        "head": "Norris is world champion — by 2 points",
        "deck": ("Verstappen wins the race, Piastri second, Norris third — "
                 "enough for a first title; McLaren's first drivers' crown "
                 "since 2008."),
        "scene": sc_f1, "region": "Middle East", "field": "Sport",
    },
    {
        "n": 5, "city": "REKO DIQ, PAKISTAN", "badge": "CONFIRMED · REUTERS",
        "head": "Eight dead hostages named",
        "deck": ("One Australian, two South Africans, five Pakistanis; "
                 "all attackers dead."),
        "scene": sc_mine, "region": "South Asia", "field": "Terror",
    },
    {
        "n": 6, "city": "KANIV, UKRAINE", "badge": "CONFIRMED · KYIV",
        "head": "Twelve dead as dam is targeted",
        "deck": ("Russian drones and missiles hit regions overnight; the "
                 "Kaniv dam is struck."),
        "scene": sc_dam, "region": "Eastern Europe", "field": "War",
    },
    {
        "n": 7, "city": "BANJUL, GAMBIA", "badge": "REPORTED · IEC",
        "head": "Barrow leads the marble count",
        "deck": ("50.3% with 22% of polls counted; Darboe 33.5%. The "
                 "official result is due tonight."),
        "scene": sc_gambia, "region": "West Africa", "field": "Elections",
    },
    {
        "n": 8, "city": "JERUSALEM", "badge": "REPORTED · ISRAELI MEDIA",
        "head": "Eisenkot races today's deadline",
        "deck": ("Plans to tell Herzog tonight he has a government — 48 of "
                 "61 seats; a Knesset vote follows next week."),
        "scene": sc_knesset, "region": "Middle East", "field": "Politics",
    },
    {
        "n": 9, "city": "BARGNY, SENEGAL", "badge": "REPORTED · 1 SOURCE",
        "head": "Faye mourns about 200 lost at sea",
        "deck": ("The president visits families after one of the deadliest "
                 "Atlantic crossings."),
        "scene": sc_boat, "region": "West Africa", "field": "Migration",
    },
    {
        "n": 10, "city": "NAROOMA, AUSTRALIA", "badge": "CONFIRMED · NSW POLICE",
        "head": "Surfer killed by shark",
        "deck": ("A man in his twenties dies at Handkerchief Beach; police "
                 "recover remains."),
        "scene": sc_shark, "region": "Oceania", "field": "Disaster",
    },
    {
        "n": 11, "city": "CANBERRA", "badge": "CONFIRMED · META",
        "head": "1.5m young accounts deleted",
        "deck": ("Meta's first-year tally under Australia's under-16s "
                 "social media ban."),
        "scene": sc_phone, "region": "Oceania", "field": "Technology",
    },
    {
        "n": 12, "city": "PARIS", "badge": "OFFICIAL · BARROT",
        "head": "France halves Russian visas",
        "deck": ("Tourist visas cut in half from 2027; diplomats need "
                 "approval to travel."),
        "scene": sc_passport, "region": "Western Europe", "field": "Diplomacy",
    },
    {
        "n": 13, "city": "RIYADH", "badge": "REPORTED · 3 SOURCES",
        "head": "Houthis threaten Riyadh towers",
        "deck": ("Al-Faisaliah tower and Aramco HQ named; a Sanaa fuel "
                 "depot is cleared."),
        "scene": sc_tower, "region": "Middle East", "field": "War",
    },
]

# (place, one-liner, source, region, field) — stories 14..37
ALSO = [
    ("English Channel", "3 migrants dead in two days trying to reach the UK",
     "UK POLICE", "Western Europe", "Migration"),
    ("Ecuador", "Floods and landslides kill at least 1; 3 missing as El Niño bites",
     "AL JAZEERA", "South America", "Weather"),
    ("Azores", "Flash floods injure at least 5 and displace dozens in São Miguel",
     "AL JAZEERA", "Western Europe", "Weather"),
    ("East Java", "Market building collapse kills 3",
     "THE HINDU", "Southeast Asia", "Disaster"),
    ("South Australia", "45°C in several towns; fire reported at Tungkillo",
     "ABC", "Oceania", "Weather"),
    ("Sri Lanka", "120 held in online-scam sweep, incl. 39 Chinese and 79 Vietnamese",
     "STRAITS TIMES", "South Asia", "Crime"),
    ("Indian Ocean", "MH370 search resumes, families of passengers say",
     "STRAITS TIMES", "Southeast Asia", "Aviation"),
    ("London", "MI6 chief warns AI poses 'catastrophic' cyber risks",
     "ABC", "Western Europe", "Cyber"),
    ("Bondi Beach", "Man arrested at tribute to 16 killed in last year's attack",
     "ABC", "Oceania", "Crime"),
    ("Beirut", "Hezbollah launches a political campaign to defend its existence",
     "3 SOURCES", "Middle East", "Politics"),
    ("Uvira, DRC", "Fighting nears the city, a year after the Rwanda deal",
     "2 SOURCES", "Central Africa", "War"),
    ("Washington", "CIA chief: Russia will not end the Ukraine war this winter",
     "SCMP", "North America", "Diplomacy"),
    ("Moscow", "Lavrov: Russia will 'never' accept Ukraine in NATO",
     "POLITICO", "Eastern Europe", "Diplomacy"),
    ("South China Sea", "China fires water cannon at a Philippine vessel, Manila says",
     "THE HINDU", "East Asia", "Diplomacy"),
    ("Madagascar", "Arrest warrant for ex-president over 5 Boeing 777s sent to Iran",
     "JEUNE AFRIQUE", "Southern Africa", "Justice"),
    ("Wellington", "Labour wins a second recount in last month's election",
     "STRAITS TIMES", "Oceania", "Elections"),
    ("Santa Clara", "Nvidia delays results filing amid Taiwan-delivery probe",
     "3 SOURCES", "North America", "Business"),
    ("Le Havre", "Tugboat strike blocks French ports: 'nothing in, nothing out'",
     "CGT", "Western Europe", "Economy"),
    ("Montevideo", "Mercosur warns over EU restrictive trade measures",
     "SUMMIT", "South America", "Trade"),
    ("Venezuela", "Machado convoy stoned on pilgrimage; cars damaged, nobody hurt",
     "3 SOURCES", "South America", "Politics"),
    ("Chennai", "Tiger T37 escapes the zoo; teams hunt it with drones — and goats",
     "GUARDIAN", "South Asia", "Environment"),
    ("French Guiana", "Remains of six shown in an 1892 Paris human zoo return home",
     "MUSÉE DE L'HOMME", "South America", "Culture"),
    ("Cologny", "Chess Game 10 under way; Sindarov leads Gukesh 5.5–3.5",
     "FIDE", "Western Europe", "Chess"),
    ("Dubai", "Briton Ryan Cornelius, 72, freed after 18 years in detention",
     "GUARDIAN", "Middle East", "Justice"),
]

# Numbered pins for the 13 card stories (lon, lat)
PINS = [(-97.8, 31.1), (56.5, 26.5), (34.5, 31.5), (54.4, 24.5), (62.0, 29.0),
        (31.5, 49.7), (-16.6, 13.4), (35.2, 31.8), (-17.4, 14.7),
        (150.1, -36.2), (149.1, -35.3), (2.35, 48.85), (46.7, 24.7)]

# Dots for the 24 one-liners (lon, lat)
DOTS = [(-1.5, 50.5), (-78.5, -0.2), (-28.0, 38.5), (112.7, -7.3),
        (138.6, -35.0), (80.7, 7.0), (95.0, -30.0), (-0.1, 51.5),
        (151.3, -33.9), (35.5, 33.9), (29.1, -3.4), (-77.0, 38.9),
        (37.6, 55.8), (114.0, 12.0), (47.5, -18.9), (174.8, -41.3),
        (-121.0, 37.4), (0.1, 49.5), (-56.2, -34.9), (-66.9, 10.5),
        (80.3, 13.1), (-52.3, 5.0), (6.1, 46.2), (55.3, 25.2)]

NUMBERS = [
    ("65", "YEARS SINCE THE LAST US MILITARY EXECUTION"),
    ("5", "TANKERS ABLAZE AT HORMUZ, IRGC CLAIMS"),
    ("423–421", "NORRIS BEATS VERSTAPPEN BY 2 POINTS"),
    ("1.5M", "UNDER-16 ACCOUNTS DELETED IN AUSTRALIA"),
    ("$91.63", "BRENT CRUDE PER BARREL"),
    ("45°C", "SOUTH AUSTRALIA HEAT"),
]

UTC_STRIP = [
    ("NIGHT", "Hamas chief killed in Gaza"),
    ("03:00", "Gambia: Barrow 50.3%"),
    ("MORNING", "Shark kills surfer, NSW"),
    ("13:00", "Verstappen wins; Norris champion"),
    ("14:00", "Chess Game 10 under way"),
    ("16:30", "Spurs–Arsenal derby"),
    ("MIDNIGHT", "Eisenkot deadline"),
]

DATE_CHECK_LEFT = ("LEFT OUT — other days' news: F1 — Hadjar's maiden pole, "
    "Abu Dhabi quali (5 Dec) · Man Utd 3–1 Coventry, Pochettino's first win "
    "(5 Dec) · Chelsea 3–0 Liverpool, Brentford 1–1 Man City (5 Dec) · "
    "Barcelona 4–1 Celta, Raphinha brace (5 Dec) · NROL-132 spy "
    "satellites launched (5 Dec, 21:00 UTC) · India passes delimitation + 33% "
    "women's quota (3 Dec) · Trump pardons Billie Holiday, made public "
    "(4 Dec) · Gaia's 2-billion-star map (2 Dec) · Alston testifies on "
    "Duterte at the ICC (4 Dec) · Papua toll 62 (5 Dec) · Fujian tunnel "
    "fire kills 26 (5 Dec)")
DATE_CHECK_NEXT = ("Not yet: Gambia official result (due tonight) · Eisenkot's "
    "call to Herzog (midnight) · Chess Game 10 result (under way) · "
    "Spurs–Arsenal result (16:30 UTC)")


def region_counts():
    regs = Counter(c["region"] for c in LEADS + MIDS)
    regs.update(r for _p, _t, _s, r, _f in ALSO)
    return regs


def field_count():
    fields = Counter(c["field"] for c in LEADS + MIDS)
    fields.update(f for _p, _t, _s, _r, f in ALSO)
    return fields


# ---------------------------------------------------------------- layout

def draw_top_bar(d):
    d.rectangle([0, 0, W, 22], fill=(8, 14, 30))
    d.text((8, 5), "THE WORLD IN ONE DAY", font=SANS_B(11), fill=(255, 255, 255))
    right = ("37 STORIES · 12 REGIONS · 21 FIELDS · EVENING EDITION · "
             "SUNDAY 6 DECEMBER 2026")
    fnt = SANS_B(9)
    d.text((W - 8 - fnt.getlength(right), 6), right, font=fnt, fill=GOLD)


def draw_masthead(d):
    title = "Sunday 6 December 2026"
    fnt = SERIF_B(38)
    d.text(((W - fnt.getlength(title)) / 2, 26), title, font=fnt, fill=GOLD)
    d.line([8, 70, W - 8, 70], fill=LINE, width=2)
    sub = "HASAN EXECUTED  ◆  FIVE TANKERS ABLAZE AT HORMUZ  ◆  HAMAS CHIEF KILLED"
    sfnt = SANS(12)
    d.text(((W - sfnt.getlength(sub)) / 2, 76), sub, font=sfnt, fill=(255, 150, 140))
    d.line([8, 96, W - 8, 96], fill=LINE, width=1)


def draw_utc_strip(d, y0=104, h=40):
    d.rectangle([8, y0, W - 8, y0 + h], fill=(8, 14, 30))
    d.text((16, y0 + 4), "THE DAY IN UTC", font=SANS_B(9), fill=GOLD)
    cw = (W - 16 - 130) / 7
    x = 16 + 130
    for time, event in UTC_STRIP:
        d.text((x, y0 + 3), time, font=SANS_B(11), fill=(255, 255, 255))
        lines = wrap_text(event, SANS(8), cw - 6)
        text_block(d, x, y0 + 17, lines, SANS(8), (200, 205, 220),
                   leading=10, max_lines=2)
        x += cw
        if time != UTC_STRIP[-1][0]:
            d.line([x - 4, y0 + 4, x - 4, y0 + h - 4], fill=(60, 70, 100), width=1)


def draw_numbers(d, y0=148, h=40):
    d.rectangle([8, y0, W - 8, y0 + h], fill=PAPER, outline=GOLD, width=1)
    cw = (W - 16) / 6
    for i, (num, label) in enumerate(NUMBERS):
        x = 8 + i * cw
        nfnt = SERIF_B(21)
        d.text((x + 8, y0 + 3), num, font=nfnt, fill=BRIGHTRED)
        lines = wrap_text(label, SANS(7), cw - 12)
        text_block(d, x + 8, y0 + 27, lines, SANS(7), GREY, leading=8,
                   max_lines=2)
        if i:
            d.line([x, y0 + 4, x, y0 + h - 4], fill=LINE, width=1)


BADGE_BG = {"CONFIRMED": NAVY, "OFFICIAL": GREEN, "REPORTED": RED,
            "CLAIM": PURPLE}


def badge_bg(label):
    return BADGE_BG.get(label.split(" ·")[0], NAVY)


def draw_lead(d, card, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=LINE, width=1)
    sh = 54
    card["scene"](d, x + 1, y + 1, w - 2, sh)
    big_fnt = SERIF_B(26)
    d.text((x + 10, y + 12), card["big"], font=big_fnt, fill=(255, 255, 255))
    tag_fnt = SANS_B(9)
    tag_x = x + 12 + big_fnt.getlength(card["big"]) + 8
    d.text((tag_x, y + 26), card["tag"], font=tag_fnt, fill=(255, 255, 255))
    my = y + 58
    num_disc(d, x + 14, my + 7, card["n"], r=10)
    d.text((x + 28, my), card["city"], font=SANS_B(10), fill=GOLD)
    badge(d, x + w - 8 - SANS_B(8).getlength(card["badge"]) - 8, my - 1,
          card["badge"], (255, 255, 255), badge_bg(card["badge"]))
    lines = wrap_text(card["head"], SERIF_B(18), w - 20)
    y2 = text_block(d, x + 10, my + 18, lines, SERIF_B(18), INK, leading=19,
                    max_lines=2)
    deck = wrap_text(card["deck"], SANS(10), w - 20)
    y3 = text_block(d, x + 10, y2 + 2, deck, SANS(10), DECK,
                    leading=11, max_lines=3)
    wy = y + 152
    d.rectangle([x + 8, wy, x + w - 8, wy + 30], fill=PANEL2)
    d.text((x + 12, wy + 2), "WHY IT MATTERS", font=SANS_B(8), fill=BRIGHTRED)
    why = wrap_text(card["why"], SANS(9), w - 28)
    text_block(d, x + 12, wy + 12, why, SANS(9), INK, leading=10, max_lines=2)
    d.text((x + 10, y + h - 12), card["src"], font=SANS(9), fill=GREY)


def draw_mid(d, card, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=LINE, width=1)
    sh = 30
    card["scene"](d, x + 1, y + 1, w - 2, sh)
    # confidence badge with the source, overlaid on the scene top-right
    blabel = card["badge"]
    bfnt = SANS_B(7)
    bw = int(bfnt.getlength(blabel)) + 8
    bx = x + w - 4 - bw
    d.rounded_rectangle([bx, y + 3, bx + bw, y + 15], radius=5,
                        fill=badge_bg(blabel))
    d.text((bx + 4, y + 5), blabel, font=bfnt, fill=(255, 255, 255))
    my = y + 33
    num_disc(d, x + 11, my + 6, card["n"], r=9)
    d.text((x + 24, my), card["city"], font=SANS_B(8), fill=GOLD)
    lines = wrap_text(card["head"], SANS_B(11), w - 12)
    y2 = text_block(d, x + 6, my + 13, lines, SANS_B(11), INK, leading=11,
                    max_lines=2)
    deck = wrap_text(card["deck"], SANS(9), w - 12)
    text_block(d, x + 6, y2 + 1, deck, SANS(9), DECK, leading=9,
               max_lines=2)

def draw_map_panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=MAPBG, outline=NAVY, width=1)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED — pin = story number",
           font=SANS_B(11), fill=NAVY)
    mx, my, mw = x + 8, y + 24, w - 16
    mh = int(mw * 130 / 360.0)  # equirectangular, lat 75..-55
    d.rectangle([mx, my, mx + mw, my + mh], fill=(233, 227, 206),
                outline=LINE, width=1)

    def to_xy(lon, lat):
        px = mx + (lon + 180) / 360.0 * mw
        py = my + (75 - lat) / 130.0 * mh
        return px, py

    def blob(points, fill):
        d.polygon([to_xy(lon, lat) for lon, lat in points], fill=fill,
                  outline=(150, 135, 100))

    # North America
    blob([(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69),
          (-85, 66), (-80, 62), (-70, 58), (-65, 45), (-75, 40), (-80, 32),
          (-85, 30), (-90, 21), (-95, 19), (-100, 16), (-105, 20),
          (-110, 23), (-115, 30), (-125, 40), (-125, 48), (-140, 60),
          (-155, 58), (-165, 60)], TAN)
    # Greenland
    blob([(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-25, 70),
          (-35, 76), (-55, 76), (-60, 70)], TAN2)
    # South America
    blob([(-80, 9), (-75, 11), (-70, 12), (-62, 10), (-55, 6), (-50, 0),
          (-44, -3), (-35, -8), (-40, -20), (-48, -28), (-58, -35),
          (-65, -41), (-68, -50), (-70, -54), (-73, -45), (-73, -35),
          (-72, -20), (-78, -10), (-80, -3), (-81, 5)], TAN)
    # Eurasia
    blob([(-10, 36), (-9, 43), (-1, 46), (-4, 48), (1, 51), (5, 53),
          (8, 57), (12, 56), (18, 56), (21, 55), (24, 58), (28, 60),
          (30, 62), (35, 66), (40, 68), (48, 69), (55, 69), (62, 70),
          (68, 72), (75, 73), (82, 74), (90, 75), (100, 77), (110, 74),
          (120, 73), (128, 71), (135, 72), (142, 72), (150, 70), (158, 69),
          (165, 67), (170, 66), (178, 65), (178, 62), (170, 60), (162, 57),
          (158, 53), (156, 51), (150, 59), (142, 55), (140, 50), (135, 45),
          (130, 42), (127, 40), (126, 38), (122, 37), (120, 34), (118, 30),
          (112, 22), (108, 18), (105, 10), (103, 8), (100, 7), (98, 12),
          (95, 16), (92, 21), (89, 22), (86, 20), (82, 17), (80, 15),
          (77, 8), (75, 12), (72, 20), (68, 23), (66, 25), (62, 25),
          (58, 25), (54, 26), (51, 28), (48, 30), (44, 29), (41, 31),
          (39, 36), (36, 36), (33, 36), (30, 36), (27, 37), (23, 36),
          (20, 40), (19, 42), (15, 44), (12, 44), (8, 44), (3, 43),
          (0, 39), (-2, 37), (-6, 36), (-9, 37)], TAN)
    # UK + Scandinavia
    blob([(-5, 50), (-3, 53), (-5, 56), (-3, 58), (0, 53), (-2, 51)], TAN2)
    blob([(5, 58), (10, 59), (12, 62), (18, 60), (21, 62), (25, 65),
          (28, 68), (25, 70), (20, 70), (15, 68), (12, 65), (8, 60)],
         TAN2)
    # Africa
    blob([(-6, 35), (-10, 31), (-15, 27), (-17, 20), (-17, 15), (-15, 11),
          (-12, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (9, 0),
          (12, -5), (13, -10), (12, -17), (15, -27), (18, -33), (20, -35),
          (26, -34), (32, -29), (35, -24), (36, -18), (40, -15), (40, -10),
          (42, -4), (45, -2), (48, 0), (51, 2), (51, 10), (48, 11),
          (44, 12), (40, 15), (38, 18), (37, 22), (35, 28), (32, 31),
          (25, 32), (19, 33), (11, 34), (10, 37), (6, 37), (0, 36)],
         TAN2)
    # India + SE Asia
    blob([(72, 20), (76, 18), (80, 15), (80, 10), (77, 8), (76, 12),
          (73, 16), (70, 20)], TAN2)
    blob([(98, 12), (100, 8), (103, 2), (104, -2), (102, -5), (100, 2),
          (97, 8)], TAN2)
    # Australia + NZ
    blob([(114, -22), (114, -30), (115, -35), (120, -34), (124, -33),
          (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
          (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
          (146, -19), (142, -15), (142, -11), (140, -18), (136, -15),
          (135, -12), (132, -12), (130, -13), (126, -14), (122, -17),
          (118, -20)], TAN2)
    blob([(167, -35), (170, -38), (174, -41), (178, -38), (174, -35)],
         TAN2)

    for gx in range(1, 6):
        gx0 = mx + gx * mw / 6
        d.line([gx0, my, gx0, my + mh], fill=(210, 200, 170), width=1)
    for gy in range(1, 4):
        gy0 = my + gy * mh / 4
        d.line([mx, gy0, mx + mw, gy0], fill=(210, 200, 170), width=1)

    for pt in DOTS:
        lon, lat = pt
        px, py = to_xy(lon, lat)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=TEAL)
    PIN_NUDGE = {1: (-12, 10), 2: (14, -12), 3: (-14, -8), 4: (-16, 12),
                 5: (12, 10), 6: (12, -10), 7: (-12, 10), 8: (14, -10),
                 9: (12, -12), 10: (-14, 6), 11: (14, 8), 12: (10, -10),
                 13: (14, 10)}
    for i, (lon, lat) in enumerate(PINS, start=1):
        px, py = to_xy(lon, lat)
        dx, dy = PIN_NUDGE.get(i, (0, 0))
        num_disc(d, px + dx, py + dy, i, r=9)

    regs = region_counts()
    order = ["Middle East", "Western Europe", "Oceania", "South America",
             "North America", "South Asia", "Eastern Europe", "West Africa",
             "Southeast Asia", "East Asia", "Central Africa", "Southern Africa"]
    parts = [f"{name} {regs[name]}" for name in order if regs.get(name)]
    ly = my + mh + 8
    d.text((x + 8, ly), "REGIONS — stories per region:",
           font=SANS_B(9), fill=NAVY)
    d.text((x + 8, ly + 12), "  ·  ".join(parts[:6]), font=SANS(9), fill=MAPINK)
    d.text((x + 8, ly + 24), "  ·  ".join(parts[6:]), font=SANS(9), fill=MAPINK)
    fields = field_count()
    fparts = [f"{name} {n}" for name, n in sorted(fields.items())]
    fy = ly + 40
    d.text((x + 8, fy), "FIELDS — 21 covered:", font=SANS_B(9), fill=NAVY)
    fnt9 = SANS(9)
    lines = []
    cur = fparts[0]
    for part in fparts[1:]:
        trial = cur + "  ·  " + part
        if fnt9.getlength(trial) <= w - 16:
            cur = trial
        else:
            lines.append(cur)
            cur = part
    if cur:
        lines.append(cur)
    text_block(d, x + 8, fy + 12, lines, fnt9, MAPINK, leading=11, max_lines=4)
    # mood of the day: three small gauges
    gy = fy + 12 + 4 * 11 + 6
    d.text((x + 8, gy), "MOOD OF THE DAY", font=SANS_B(9), fill=NAVY)
    gauges = [("TENSION", 0.9, RED), ("MARKETS", 0.85, RED),
              ("HEAT", 0.8, ORANGE)]
    gx = x + 8
    gw = (w - 16 - 2 * 12) / 3
    for label, frac, col in gauges:
        d.text((gx, gy + 13), label, font=SANS_B(8), fill=MAPGREY)
        d.rectangle([gx, gy + 24, gx + gw, gy + 30], fill=(220, 214, 196))
        d.rectangle([gx, gy + 24, gx + gw * frac, gy + 30], fill=col)
        gx += gw + 12
    d.text((x + 8, y + h - 14),
           "● numbered pin = one of the 13 card stories   ● dot = one of the 24 more",
           font=SANS(8), fill=MAPGREY)


def draw_also_panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=LINE, width=1)
    d.text((x + 8, y + 5), "ALSO ON SUNDAY — 24 MORE STORIES",
           font=SANS_B(11), fill=GOLD)
    d.text((x + w - 8 - SANS(9).getlength("nos. 14–37"), y + 6),
           "nos. 14–37", font=SANS(9), fill=GREY)
    col_w = (w - 24) // 2
    fnt = SANS(9)
    fnt_b = SANS_B(9)
    top = y + 24
    per_col = 12
    for col in range(2):
        items = ALSO[col * per_col:(col + 1) * per_col]
        cy = top
        for k, (place, text, src, _region, _field) in enumerate(items):
            n = 14 + col * per_col + k
            d.text((x + 8 + col * (col_w + 8), cy), f"{n}.",
                   font=fnt_b, fill=BRIGHTRED)
            tx = x + 30 + col * (col_w + 8)
            full = f"{place}: {text} — {src}"
            lines = wrap_text(full, fnt, col_w - 24)
            cy = text_block(d, tx, cy, lines, fnt, INK, leading=11,
                            max_lines=2)
    d.text((x + 8, y + h - 14),
           "Every story first reported on Sunday 6 December 2026.",
           font=SANS(8), fill=GREY)


def draw_date_check(d, y0, h):
    d.rectangle([8, y0, W - 8, y0 + h], outline=RED, width=2)
    d.rectangle([8, y0, 96, y0 + h], fill=RED)
    d.text((14, y0 + 4), "DATE", font=SANS_B(11), fill=(255, 255, 255))
    d.text((14, y0 + 16), "CHECK", font=SANS_B(11), fill=(255, 255, 255))
    fnt = SANS(8)
    l1 = wrap_text(DATE_CHECK_LEFT, fnt, W - 8 - 104 - 8)
    text_block(d, 104, y0 + 3, l1, fnt, INK, leading=10, max_lines=3)
    l2 = wrap_text(DATE_CHECK_NEXT, fnt, W - 8 - 104 - 8)
    text_block(d, 104, y0 + 33, l2, fnt, INK, leading=10, max_lines=1)


def draw_footer(d, y0):
    d.text((8, y0), "CONFIRMED 2+ outlets  ·  OFFICIAL on the record  ·  "
                    "REPORTED one outlet  ·  CLAIM one side's word",
           font=SANS_B(9), fill=(200, 205, 220))
    right = "Times UTC · c. = approximate · pictures and map drawn in code, not photos"
    fnt = SANS(9)
    d.text((W - 8 - fnt.getlength(right), y0), right, font=fnt, fill=GREY)


def main():
    n = len(LEADS) + len(MIDS) + len(ALSO)
    regs = region_counts()
    assert n == 37, f"story count {n} != 37"
    assert sum(regs.values()) == 37, f"region counts sum {sum(regs.values())}"
    assert len(regs) == 12, f"regions {len(regs)} != 12"
    assert len(field_count()) == 21, f"fields {len(field_count())} != 21"
    assert len(PINS) == 13 and len(ALSO) == 24 and len(DOTS) == 24
    print(f"stories={n} regions={len(regs)} fields={len(field_count())} "
          f"drawn={len(LEADS) + len(MIDS)}")

    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    draw_top_bar(d)
    draw_masthead(d)
    draw_utc_strip(d, y0=104, h=40)
    draw_numbers(d, y0=148, h=40)

    # 3 lead cards
    lx, ly, lw, lh, gap = 8, 192, 328, 196, 8
    for i, card in enumerate(LEADS):
        draw_lead(d, card, lx + i * (lw + gap), ly, lw, lh)
    # mid header + 10 mid cards, 5 per row
    my = ly + lh + 6
    d.text((8, my), "THE DAY IN TEN MORE", font=SANS_B(12), fill=GOLD)
    d.text((W - 8 - SANS(9).getlength("10 stories · 12 regions"), my + 2),
           "10 stories · 12 regions", font=SANS(9), fill=GREY)
    my += 18
    mw_, mh_, mgap = 196, 88, 8
    for i, card in enumerate(MIDS):
        row, col = divmod(i, 5)
        draw_mid(d, card, 8 + col * (mw_ + mgap), my + row * (mh_ + 4),
                 mw_, mh_)
    # bottom: map left, also right
    by = my + 2 * mh_ + 4 + 8
    bh = 348
    draw_map_panel(d, 8, by, 470, bh)
    draw_also_panel(d, 8 + 470 + 8, by, W - 16 - 478, bh)
    # date check + footer
    dy = by + bh + 8
    draw_date_check(d, dy, 52)
    draw_footer(d, dy + 52 + 6)

    img.save(OUT_PATH, format="PNG", optimize=True)
    print(f"wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
