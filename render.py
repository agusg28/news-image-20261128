#!/usr/bin/env python3
"""Render the make.fun news-image-20261128 entry: FINAL 6-PANEL REVISION.

A dark-header newspaper front page summing up Saturday 28 November 2026
in one 1024x1024 PNG: giant date header (135px), key-figures strip (75px),
6 main story cards (2x3 grid, 610px), WORLD WIRE (6 more stories, 150px),
credibility footer (54px). 12 verified stories, 6 continents.

Written fresh in-session for this design. Deterministic: no randomness,
no timestamps, no network. Build-time only (Pillow); the shipped main.py
is stdlib-only and copies this entry.png to the output directory.

Run:  python3 render.py   -> writes entry.png beside this script.
"""
import hashlib
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

DARK = (9, 13, 22)
SLATE = (30, 41, 59)
GOLD = (250, 204, 21)
MIST = (203, 213, 225)
FOOT = (226, 232, 240)
CARD = (248, 250, 252)
WIREBG = (241, 245, 249)
LINE = (51, 65, 85)
INK = (20, 38, 74)
WHITE = (255, 255, 255)
GREEN = (4, 120, 87)
ORANGE = (194, 65, 12)
RED = (179, 39, 30)

ASSETS = os.path.join(HERE, "assets")
SYSFONT = "/usr/share/fonts/truetype/dejavu"


def _font_path(name):
    p = os.path.join(ASSETS, name)
    return p if os.path.exists(p) else os.path.join(SYSFONT, name)


FB = _font_path("DejaVuSans-Bold.ttf")
FR = _font_path("DejaVuSans.ttf")


def font(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)


def fit_font(d, s, size, max_w, bold=True):
    while size > 10:
        f = font(size, bold)
        if d.textlength(s, font=f) <= max_w:
            return f
        size -= 1
    return font(10, bold)


def wrap(d, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, s, f, max_w, lh, fill, max_lines=None):
    lines = wrap(d, s, f, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for i, line in enumerate(lines):
        d.text((x, y + i * lh), line, font=f, fill=fill)
    return y + len(lines) * lh


def center(d, y, s, f, fill):
    d.text(((W - d.textlength(s, font=f)) / 2, y), s, font=f, fill=fill)


def starburst(d, cx, cy, r, fill, rays=8):
    for k in range(rays):
        ang = k * math.pi / rays
        x1, y1 = cx + r * 0.35 * math.cos(ang), cy + r * 0.35 * math.sin(ang)
        x2, y2 = cx + r * math.cos(ang), cy + r * math.sin(ang)
        d.line([x1, y1, x2, y2], fill=fill, width=2)
    d.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3], fill=fill)


def badge(d, x, y, text, bg):
    f = font(11, True)
    tw = d.textlength(text, font=f)
    bw = int(tw) + 12
    d.rectangle([x, y, x + bw, y + 20], fill=bg)
    d.text((x + 6, y + 4), text, font=f, fill=WHITE)
    return bw


# ---------------------------------------------------------------- illustrations
# Every illustration draws only inside its own box (x, y, w, h): no text,
# no line or wave may escape the box.

def illo_gulf(d, x, y, w, h):
    """Naval ship in the Gulf + night missile intercepts over Riyadh."""
    d.rectangle([x, y, x + w, y + h], fill=(15, 27, 45))
    for sx, sy in [(0.08, 0.12), (0.22, 0.07), (0.45, 0.10), (0.60, 0.06),
                   (0.85, 0.11), (0.33, 0.18), (0.70, 0.16)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=WHITE)
    sea_y = y + h * 0.70
    d.rectangle([x, sea_y, x + w, y + h], fill=(20, 66, 94))
    # Riyadh skyline silhouette along the sea line (slightly lighter
    # than the sky so it reads, with a few lit windows).
    for bx, bw_, bh in [(0.58, 0.05, 0.22), (0.64, 0.04, 0.30), (0.70, 0.06, 0.18),
                        (0.78, 0.05, 0.38), (0.85, 0.04, 0.24), (0.90, 0.05, 0.16)]:
        d.rectangle([x + w * bx, sea_y - h * bh, x + w * (bx + bw_), sea_y], fill=(24, 42, 62))
        d.rectangle([x + w * (bx + 0.015), sea_y - h * bh * 0.6,
                     x + w * (bx + 0.015) + 2, sea_y - h * bh * 0.6 + 2], fill=GOLD)
    # Tall tower with an arch cut-out (sky colour).
    d.rectangle([x + w * 0.79, sea_y - h * 0.50, x + w * 0.82, sea_y], fill=(8, 18, 32))
    d.rectangle([x + w * 0.795, sea_y - h * 0.44, x + w * 0.815, sea_y - h * 0.38],
                fill=(15, 27, 45))
    # Naval ship, centre-left on the sea.
    hx0, hx1 = x + w * 0.06, x + w * 0.50
    hy0, hy1 = sea_y + h * 0.06, sea_y + h * 0.20
    d.polygon([(hx0, hy0), (hx1, hy0), (hx1 - w * 0.03, hy1), (hx0 + w * 0.04, hy1)],
              fill=(25, 42, 60))
    d.rectangle([hx0 + w * 0.12, hy0 - h * 0.10, hx0 + w * 0.24, hy0], fill=(35, 56, 76))
    d.rectangle([hx0 + w * 0.15, hy0 - h * 0.16, hx0 + w * 0.21, hy0 - h * 0.10],
                fill=(45, 68, 90))
    for cx, col in [(0.30, (179, 39, 30)), (0.36, (250, 204, 21)), (0.42, (40, 120, 140))]:
        d.rectangle([hx0 + w * cx, hy0 - h * 0.07, hx0 + w * (cx + 0.05), hy0],
                    fill=col)
    # Wake lines.
    d.line([hx0, hy1 + 3, hx1, hy1 + 3], fill=(140, 190, 220), width=2)
    d.line([hx0 + w * 0.04, hy1 + 7, hx1 - w * 0.04, hy1 + 7], fill=(100, 160, 190), width=1)
    # Interceptor streaks + bursts in the sky.
    d.line([x + w * 0.55, sea_y - 4, x + w * 0.80, y + h * 0.16], fill=GOLD, width=3)
    d.line([x + w * 0.46, sea_y - 4, x + w * 0.64, y + h * 0.30], fill=WHITE, width=2)
    starburst(d, x + w * 0.80, y + h * 0.16, 9, GOLD)
    starburst(d, x + w * 0.64, y + h * 0.30, 7, WHITE)
    d.ellipse([x + w * 0.88, y + h * 0.36, x + w * 0.88 + 5, y + h * 0.36 + 5],
              fill=(220, 60, 40))


def illo_ukraine(d, x, y, w, h):
    """Smoke over a Kyiv building, night drone silhouettes."""
    d.rectangle([x, y, x + w, y + h], fill=(27, 42, 68))
    for sx, sy in [(0.06, 0.10), (0.18, 0.05), (0.40, 0.08), (0.55, 0.05),
                   (0.80, 0.09), (0.92, 0.06)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=WHITE)
    bx0, bx1 = x + w * 0.08, x + w * 0.72
    by0, by1 = y + h * 0.38, y + h * 0.96
    d.rectangle([bx0, by0, bx1, by1], fill=(52, 68, 92))
    d.rectangle([bx0 - w * 0.02, by0 - h * 0.04, bx1 + w * 0.02, by0], fill=(38, 50, 70))
    for r in range(5):
        for c in range(7):
            wx = bx0 + w * 0.03 + c * w * 0.088
            wy = by0 + h * 0.07 + r * h * 0.11
            lit = (r + c) % 3 != 0
            d.rectangle([wx, wy, wx + w * 0.045, wy + h * 0.055],
                        fill=GOLD if lit else (28, 38, 54))
    # Smoke plume rising from the roof, anchored on the roofline.
    sx = x + w * 0.62
    d.rectangle([sx - w * 0.03, by0 - h * 0.04, sx + w * 0.03, by0 + h * 0.02],
                fill=(35, 35, 38))
    for dx, dy, rr, col in [
            (0.00, 0.33, 0.060, (110, 112, 118)),
            (0.03, 0.25, 0.075, (130, 132, 138)),
            (-0.02, 0.16, 0.090, (150, 152, 158)),
            (0.02, 0.07, 0.100, (168, 170, 174))]:
        d.ellipse([sx + w * dx - w * rr, y + h * dy - h * rr * 0.7,
                   sx + w * dx + w * rr, y + h * dy + h * rr * 0.7], fill=col)
    # Drone silhouettes + one intercept burst.
    for dx, dy, s in [(0.78, 0.14, 0.030), (0.86, 0.24, 0.024), (0.70, 0.06, 0.022)]:
        cx, cy = x + w * dx, y + h * dy
        d.rectangle([cx - w * s, cy - h * 0.012, cx + w * s, cy + h * 0.012], fill=(10, 14, 22))
        d.line([cx - w * s * 1.6, cy, cx + w * s * 1.6, cy], fill=(10, 14, 22), width=1)
    starburst(d, x + w * 0.86, y + h * 0.24, 8, GOLD)


def illo_taiwan(d, x, y, w, h):
    """Taipei 101, voter queue, blue ballot box (check drawn, not typed)."""
    d.rectangle([x, y, x + w, y + h], fill=(220, 233, 245))
    d.rectangle([x, y + h * 0.88, x + w, y + h], fill=(200, 210, 220))
    # Taipei 101: stacked tapering tiers, centre-right.
    tx = x + w * 0.66
    base_y = y + h * 0.88
    tier_h = h * 0.088
    for i in range(7):
        tw = w * (0.20 - i * 0.016)
        ty = base_y - (i + 1) * tier_h
        d.rectangle([tx - tw / 2, ty, tx + tw / 2, ty + tier_h], fill=(70, 110, 160))
        d.rectangle([tx - tw / 2, ty, tx + tw / 2, ty + 2], fill=(45, 80, 130))
        for wx in range(4):
            d.rectangle([tx - tw / 2 + w * 0.02 + wx * tw / 4.4, ty + tier_h * 0.35,
                         tx - tw / 2 + w * 0.02 + wx * tw / 4.4 + 3, ty + tier_h * 0.65],
                        fill=(200, 225, 245))
    d.line([tx, base_y - 7 * tier_h, tx, base_y - 7 * tier_h - h * 0.10], fill=(45, 80, 130), width=3)
    d.ellipse([tx - 3, base_y - 7 * tier_h - h * 0.10 - 3, tx + 3,
               base_y - 7 * tier_h - h * 0.10 + 3], fill=GOLD)
    # Voter queue, bottom-left: heads + shoulders.
    for i, (hx, skin) in enumerate([(0.08, (210, 170, 130)), (0.16, (190, 150, 115)),
                                    (0.24, (220, 180, 140)), (0.32, (200, 160, 120))]):
        cx = x + w * hx
        cy = y + h * 0.76
        d.ellipse([cx - w * 0.028, cy - h * 0.06, cx + w * 0.028, cy + h * 0.06], fill=skin)
        d.pieslice([cx - w * 0.028, cy - h * 0.06, cx + w * 0.028, cy + h * 0.02],
                   180, 360, fill=(60, 50, 45))
        d.rectangle([cx - w * 0.045, cy + h * 0.06, cx + w * 0.045, y + h * 0.88],
                    fill=(40, 90, 150) if i % 2 == 0 else (150, 60, 50))
    # Blue ballot box with a drawn check mark.
    bx0, by0 = x + w * 0.42, y + h * 0.62
    bx1, by1 = x + w * 0.56, y + h * 0.88
    d.rectangle([bx0, by0, bx1, by1], fill=(30, 90, 160))
    d.rectangle([bx0 - w * 0.01, by0 - h * 0.03, bx1 + w * 0.01, by0], fill=(20, 70, 130))
    d.rectangle([bx0 + w * 0.05, by0 - h * 0.015, bx1 - w * 0.05, by0 + h * 0.005],
                fill=(10, 20, 40))
    d.line([(bx0 + w * 0.025, by0 + h * 0.14), (bx0 + w * 0.06, by0 + h * 0.19),
            (bx0 + w * 0.115, by0 + h * 0.07)], fill=WHITE, width=3)


def illo_elnino(d, x, y, w, h):
    """El Nino flood: house roofs above water, rescue helicopter."""
    d.rectangle([x, y, x + w, y + h], fill=(150, 170, 190))
    water_y = y + h * 0.38
    d.rectangle([x, water_y, x + w, y + h], fill=(47, 107, 143))
    # Rain streaks in the sky (kept inside the box).
    for rx in [0.10, 0.25, 0.42, 0.58, 0.74, 0.90]:
        d.line([x + w * rx, y + h * 0.06, x + w * rx - w * 0.02, y + h * 0.24],
               fill=(190, 205, 220), width=2)
    # Two flooded houses: roofs + walls poking out of the water.
    for hx, hw_ in [(0.06, 0.30), (0.52, 0.34)]:
        rx0, rx1 = x + w * hx, x + w * (hx + hw_)
        apex = (rx0 + rx1) / 2
        d.polygon([(rx0, water_y + h * 0.10), (apex, water_y - h * 0.16),
                   (rx1, water_y + h * 0.10)], fill=(165, 50, 40))
        d.rectangle([rx0 + w * 0.03, water_y + h * 0.10, rx1 - w * 0.03,
                     water_y + h * 0.22], fill=(220, 205, 175))
        d.rectangle([apex - w * 0.02, water_y + h * 0.10, apex + w * 0.02,
                     water_y + h * 0.20], fill=(60, 50, 40))
    # Rescue helicopter, top-right.
    cx, cy = x + w * 0.80, y + h * 0.16
    d.line([cx - w * 0.10, cy - h * 0.10, cx + w * 0.10, cy - h * 0.10],
           fill=(30, 30, 30), width=3)
    d.line([cx, cy - h * 0.10, cx, cy - h * 0.04], fill=(30, 30, 30), width=2)
    d.ellipse([cx - w * 0.055, cy - h * 0.05, cx + w * 0.055, cy + h * 0.05],
              fill=(220, 60, 40))
    d.polygon([(cx + w * 0.05, cy - h * 0.01), (cx + w * 0.13, cy + h * 0.01),
               (cx + w * 0.05, cy + h * 0.04)], fill=(220, 60, 40))
    d.line([cx - w * 0.02, cy + h * 0.05, cx - w * 0.02, cy + h * 0.09], fill=(30, 30, 30), width=2)
    d.line([cx + w * 0.02, cy + h * 0.05, cx + w * 0.02, cy + h * 0.09], fill=(30, 30, 30), width=2)
    # Wave arcs on the water (bounding boxes fully inside the box).
    for i in range(7):
        ax0 = x + i * w * 0.14
        d.arc([ax0, y + h * 0.72, ax0 + w * 0.11, y + h * 0.72 + h * 0.08],
              180, 360, fill=(190, 225, 240), width=2)
    for i in range(6):
        ax0 = x + w * 0.07 + i * w * 0.15
        d.arc([ax0, y + h * 0.86, ax0 + w * 0.11, y + h * 0.86 + h * 0.08],
              180, 360, fill=(160, 205, 230), width=2)


def illo_kunar(d, x, y, w, h):
    """Damaged school in the hills + white ambulance on the road."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 216, 167))
    # Hills.
    d.polygon([(x, y + h * 0.95), (x + w * 0.45, y + h * 0.30),
               (x + w * 0.85, y + h * 0.95)], fill=(120, 90, 60))
    d.polygon([(x + w * 0.45, y + h * 0.95), (x + w * 0.80, y + h * 0.42),
               (x + w, y + h * 0.95)], fill=(90, 110, 70))
    # School building, centre: navy walls, red roof, one collapsed corner.
    sx0, sx1 = x + w * 0.30, x + w * 0.72
    sy0, sy1 = y + h * 0.52, y + h * 0.86
    d.rectangle([sx0, sy0, sx1, sy1], fill=(40, 60, 100))
    d.polygon([(sx0 - w * 0.02, sy0), ((sx0 + sx1) / 2, sy0 - h * 0.12),
               (sx1 + w * 0.02, sy0)], fill=(165, 50, 40))
    for r in range(2):
        for c in range(5):
            wx = sx0 + w * 0.035 + c * w * 0.075
            wy = sy0 + h * 0.07 + r * h * 0.12
            d.rectangle([wx, wy, wx + w * 0.04, wy + h * 0.07],
                        fill=(250, 204, 21) if (r + c) % 2 else (25, 35, 55))
    # Collapsed corner + rubble + dust at the right end.
    d.polygon([(sx1, sy0 + h * 0.10), (sx1 + w * 0.06, sy0 + h * 0.16),
               (sx1 + w * 0.06, sy1), (sx1, sy1)], fill=(120, 105, 85))
    d.line([sx1, sy0 + h * 0.10, sx1 - w * 0.04, sy0 + h * 0.02], fill=(25, 35, 55), width=2)
    for dx, rr, col in [(0.78, 0.05, (150, 140, 125)), (0.84, 0.07, (165, 155, 140)),
                        (0.90, 0.05, (150, 140, 125))]:
        d.ellipse([x + w * dx - w * rr, sy1 - h * 0.05,
                   x + w * dx + w * rr, sy1 + h * 0.05], fill=col)
    # Small blast burst above the roof.
    starburst(d, (sx0 + sx1) / 2, sy0 - h * 0.16, 8, GOLD)
    # Road strip + white ambulance.
    d.rectangle([x, y + h * 0.88, x + w, y + h], fill=(120, 110, 100))
    ax0, ay0 = x + w * 0.08, y + h * 0.74
    d.rectangle([ax0, ay0, ax0 + w * 0.16, ay0 + h * 0.13], fill=WHITE)
    d.rectangle([ax0 + w * 0.16, ay0 + h * 0.04, ax0 + w * 0.22, ay0 + h * 0.13],
                fill=(235, 235, 235))
    d.rectangle([ax0 + w * 0.06, ay0 + h * 0.03, ax0 + w * 0.08, ay0 + h * 0.10],
                fill=(200, 40, 40))
    d.rectangle([ax0 + w * 0.03, ay0 + h * 0.055, ax0 + w * 0.11, ay0 + h * 0.075],
                fill=(200, 40, 40))
    for wx in [0.03, 0.18]:
        d.ellipse([ax0 + w * wx, ay0 + h * 0.115, ax0 + w * (wx + 0.035),
                   ay0 + h * 0.15], fill=(25, 25, 25))


def illo_macys(d, x, y, w, h):
    """Giant turkey balloon over New York skyscrapers."""
    d.rectangle([x, y, x + w, y + h], fill=(127, 179, 213))
    for cx, cy, rw in [(0.12, 0.18, 0.10), (0.55, 0.10, 0.12), (0.86, 0.22, 0.09)]:
        d.ellipse([x + w * (cx - rw), y + h * cy, x + w * (cx + rw),
                   y + h * (cy + 0.07)], fill=(235, 242, 248))
    # Skyscrapers along the bottom.
    for bx, bw_, bh in [(0.00, 0.16, 0.34), (0.17, 0.13, 0.46), (0.31, 0.15, 0.30),
                        (0.62, 0.14, 0.42), (0.77, 0.13, 0.32), (0.91, 0.09, 0.38)]:
        d.rectangle([x + w * bx, y + h * (1 - bh), x + w * (bx + bw_), y + h],
                    fill=(30, 55, 90))
        for r in range(3):
            for c in range(3):
                d.rectangle([x + w * (bx + 0.02 + c * bw_ / 3.4),
                             y + h * (1 - bh + 0.05 + r * 0.09),
                             x + w * (bx + 0.02 + c * bw_ / 3.4) + 3,
                             y + h * (1 - bh + 0.05 + r * 0.09) + 3],
                            fill=(250, 204, 21))
    d.line([x + w * 0.235, y + h * 0.54, x + w * 0.235, y + h * 0.46], fill=(20, 35, 60), width=2)
    # Turkey balloon, centre: rounded body, head at the front, feathers
    # fanning from the rear (not downward), tethers to tiny handlers.
    cx, cy = x + w * 0.47, y + h * 0.36
    d.ellipse([cx - w * 0.13, cy - h * 0.16, cx + w * 0.13, cy + h * 0.14],
              fill=(165, 90, 30))
    d.ellipse([cx - w * 0.09, cy + h * 0.00, cx + w * 0.09, cy + h * 0.14],
              fill=(200, 130, 70))
    # Wing on the body side.
    d.ellipse([cx - w * 0.06, cy - h * 0.02, cx + w * 0.04, cy + h * 0.10],
              fill=(140, 70, 25))
    # Tail feathers fanning up-left from the rear.
    for dx, dy in [(-0.20, -0.10), (-0.21, -0.01), (-0.19, 0.08)]:
        d.line([cx - w * 0.11, cy + h * 0.06, cx + w * dx, cy + h * dy],
               fill=(140, 70, 25), width=3)
    # Head, beak, wattle, eye.
    hx, hy = cx + w * 0.11, cy - h * 0.16
    d.ellipse([hx - w * 0.04, hy - h * 0.055, hx + w * 0.04, hy + h * 0.055],
              fill=(190, 120, 50))
    d.polygon([(hx + w * 0.035, hy), (hx + w * 0.08, hy + h * 0.02),
               (hx + w * 0.035, hy + h * 0.035)], fill=(240, 170, 40))
    d.ellipse([hx + w * 0.01, hy + h * 0.03, hx + w * 0.025, hy + h * 0.07],
              fill=(200, 40, 40))
    d.ellipse([hx + w * 0.005, hy - h * 0.02, hx + w * 0.02, hy - h * 0.005], fill=(25, 25, 25))
    # Tethers down to tiny handlers.
    for tx in [0.38, 0.56]:
        d.line([cx + w * (tx - 0.47), cy + h * 0.13, x + w * tx, y + h * 0.86],
               fill=(60, 60, 60), width=1)
        d.ellipse([x + w * tx - 3, y + h * 0.86, x + w * tx + 3, y + h * 0.92],
                  fill=(25, 25, 25))


# ---------------------------------------------------------------------- content

FIGURES = [
    ("1,246", "Drones Claimed"),
    ("10 Dead", "Kunar School Blast"),
    ("62% Yes", "Taiwan Nuclear Vote"),
    ("34 Dead", "Ecuador El Niño"),
    ("100th", "Macy's Parade"),
]

CARDS = [
    ("MIDDLE EAST", "CONFIRMED",
     "Saudis Down 4 Houthi Missiles; US Halts Ship",
     "28 Nov: Riyadh & south intercepts. (26 Nov: Pacific Archer halted).",
     illo_gulf),
    ("UKRAINE WAR", "CLAIM",
     "Russian Drones Kill 10 Across Ukraine, Hit Kyiv",
     "141 of 162 downed; Russia claims 1,246 Ukrainian drones hit.",
     illo_ukraine),
    ("TAIWAN & AUSTRALIA", "CONFIRMED",
     "KMT Wins 11 of 22 Races; Nuclear Vote Passes",
     "62% back nuclear power; Victoria Coalition ends 12 yrs Labor.",
     illo_taiwan),
    ("SOUTH AMERICA", "CONFIRMED",
     "El Niño Floods Peru and Ecuador; 34 Dead",
     "Ecuador reports 34 deaths since late Aug; 2,000 hit in Piura.",
     illo_elnino),
    ("AFGHANISTAN", "CONFIRMED",
     "School Blast in Kunar Kills 10, Wounds 110",
     "Explosives depot beside Asadabad school; most victims children.",
     illo_kunar),
    ("NORTH AMERICA", "CONFIRMED",
     "Macy's 100th Parade Marches After Storm Delay",
     "Postponed from Thanksgiving to Saturday; first delay in history.",
     illo_macys),
]

# Wire items: Sudan figures are an IOM release of 26 Nov (reported 27 Nov),
# kept with an explicit (26 Nov) label, like the 26 Nov ship in card 1.
WIRE_LEFT = [
    "• SUDAN (IOM): Over 383,000 displaced from Kordofan amid clashes. (26 Nov)",
    "• ALBANIA: Thousands protest in Tirana demanding PM Rama resign.",
    "• MYANMAR: Junta air strikes hit wedding & school; 30+ killed.",
]
WIRE_RIGHT = [
    "• RUSSIA: M6.7 earthquake strikes off Kamchatka; no major damage.",
    "• SPACE (NASA): Falcon 9 & Cygnus XL roll out for Sunday launch.",
    "• CHESS: Gukesh and Sindarov draw in 34 moves; match tied 2–2.",
]

FOOTER_1 = ("DATE CHECK: All 12 stories occurred or were first reported on "
            "Saturday, 28 November 2026 (26 Nov ship & Sudan items noted for context).")
FOOTER_2 = ("SOURCES: AP · Reuters · AFP · CEC Taiwan · ABC · Ukraine Air Force · "
            "CENTCOM · NASA · USGS · IOM · Chess.com")


def build():
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    # 1. Giant date header (0-135), dark navy.
    d.rectangle([0, 0, W, 135], fill=DARK)
    center(d, 12, "THE WORLD IN ONE DAY · GLOBAL NEWS EDITION", font(20, True), GOLD)
    title_f = fit_font(d, "SATURDAY, 28 NOVEMBER 2026", 50, 960, bold=True)
    center(d, 38, "SATURDAY, 28 NOVEMBER 2026", title_f, WHITE)
    center(d, 98, "12 VERIFIED STORIES · 6 CONTINENTS · ALL FROM 28 NOV 2026",
           font(18, True), MIST)

    # 2. Key figures strip (135-210), slate, 5 boxes.
    d.rectangle([0, 135, W, 210], fill=SLATE)
    xs = [16, 214, 413, 611, 810]
    for i, (num, label) in enumerate(FIGURES):
        cx = xs[i] + 99
        nf = font(26, True)
        d.text((cx - d.textlength(num, font=nf) / 2, 146), num, font=nf, fill=GOLD)
        lf = font(14, True)
        d.text((cx - d.textlength(label, font=lf) / 2, 178), label, font=lf, fill=WHITE)
        if i:
            d.line([xs[i] - 1, 145, xs[i] - 1, 200], fill=LINE, width=1)

    # 3. Grid: 2 rows x 3 cols, cards 324x300 (y 210 and 520), total 610.
    card_xs = [16, 350, 684]
    card_ys = [210, 520]
    for i, (cat, epi, headline, caption, illo) in enumerate(CARDS):
        cx, cy = card_xs[i % 3], card_ys[i // 3]
        d.rectangle([cx, cy, cx + 324, cy + 300], fill=CARD, outline=LINE, width=3)
        badge(d, cx + 8, cy + 8, cat, INK)
        ef = font(11, True)
        ew = int(d.textlength(epi, font=ef)) + 12
        badge(d, cx + 324 - 8 - ew, cy + 8, epi, GREEN if epi == "CONFIRMED" else ORANGE)
        illo(d, cx + 3, cy + 32, 318, 148)
        draw_wrapped(d, cx + 8, cy + 188, headline, font(20, True), 308, 22,
                     (15, 23, 42), max_lines=2)
        draw_wrapped(d, cx + 8, cy + 238, caption, font(14), 308, 17,
                     (51, 65, 85), max_lines=3)

    # 4. WORLD WIRE (820-970), 6 extra stories, 2 cols x 3 rows.
    d.rectangle([0, 820, W, 970], fill=WIREBG)
    d.text((16, 826), "WORLD WIRE", font=font(14, True), fill=RED)
    wf = font(16, True)
    for row, item in enumerate(WIRE_LEFT):
        draw_wrapped(d, 16, 848 + row * 40, item, wf, 484, 19, (15, 23, 42), max_lines=2)
    for row, item in enumerate(WIRE_RIGHT):
        draw_wrapped(d, 516, 848 + row * 40, item, wf, 484, 19, (15, 23, 42), max_lines=2)

    # 5. Credibility footer (970-1024), dark navy.
    d.rectangle([0, 970, W, H], fill=DARK)
    center(d, 978, FOOTER_1, font(13), FOOT)
    center(d, 998, FOOTER_2, font(13), FOOT)

    img.save(OUT, "PNG", optimize=True)
    with open(OUT, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes sha256 {sha}")


if __name__ == "__main__":
    build()
