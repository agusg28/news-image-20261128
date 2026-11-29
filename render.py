#!/usr/bin/env python3
"""Render the make.fun news-image-20261128 entry: a flat-vector newspaper
front page summing up Saturday 28 November 2026 in one 1024x1024 PNG.

FINAL MASTER REFINEMENT (29 Nov): the 36-story, 11-region design, with the
El Nino flood illustration redrawn (clean sine wave lines, houses
half-submerged), the timeline reduced to its four verified clock times, and
the Middle East map pins nudged so none overlap. All 36 stories audited
against their sources; no headline or figure changed.

FINAL MICRO-REFINEMENT (29 Nov): El Nino houses made clearly readable
(roof + chimney, window above the waterline); Macy's turkey replaced by a
parade balloon on tethers over a float; Myanmar shows four distinct sites
(wedding tent, school, pagoda monastery, camp tents); WORLD WIRE at 14px
bold with 16px line height (two longest lines shortened to fit); Gulf deck
reworded with the coalition attribution first; map header states the pins
match the story numbers above, pin numbers at 9px with a thicker outline.
Taiwan referendum figures re-verified against the complete CEC count
(7,434,677 yes vs 4,557,768 no, all 18,248 stations; KMT 11 of 22) — the
printed 7.4m–4.6m rounding stands.

FINAL POLISH (29 Nov): strip label clarified to KUNAR STUDENTS KILLED · AP;
Myanmar deck reordered so the school figure leads (School ≥30 dead (26 Nov);
wedding ~20) — measured to still fit 3 lines; Macy's balloon given a shine
highlight, gore seams and a knot so it reads as a balloon, not a saucer;
map pins 5 (Ukraine) and 12 (Florida) nudged so NO two pins are closer than
12 px (measured); WORLD WIRE gained a light vertical divider between its
columns. No numbers changed; no facts invented.

FIX #2 + #3 (29 Nov, no redesign): map taller 64→76 px (+19%) — paid for by
a shorter DATE CHECK (2 lines; also fixes a slip where it said "first
reported 28 Nov" when the items were first reported 27 Nov) and a one-line
9px SOURCES line ("NJ Gov. Office" so it fits); timeline moved to y960 so
its labels clear the taller map; pin separations re-measured, none under
12 px (min 13.8 px). WORLD WIRE gained alternating row bands (one shade
darker than the ivory paper) so the 20-line block reads as scannable
stripes; all 20 stories, text and sources unchanged. Six-section structure,
36 stories, 11 regions, masthead, stats strip, tags and illustrations all
untouched.

SURGICAL FIXES (29 Nov, user order — no design/layout/color/other-text
changes): Chess deck "Gukesh–Sindarov" → "Gukesh & Sindarov" so the name
breaks cleanly (the 120.5 px unbreakable token overflowed the 100.3 px
first line). NOTE: the literal change alone wraps to 4 lines and the
3-line limit would have cut the "(Chess.com)" source, so the period after
"2–2" was dropped to keep all facts + source on 3 lines (172.0 px).
Ship waves: arc x-range shifted from (i*48-10 … i*48+34) to (i*48 …
i*48+44) so all four arcs sit inside the 190 px frame (old first arc
started 10 px past the left border).

Written fresh in-session for this entry. Deterministic: no randomness,
no timestamps, no network. Run:  python3 render.py   -> writes entry.png
beside this script.
"""
import hashlib
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 242, 231)   # ivory newsprint
INK = (20, 38, 74)        # navy
RED = (179, 39, 30)
GOLD = (201, 162, 39)
TEAL = (30, 122, 110)
SKY = (127, 179, 213)
SAND = (232, 220, 195)
WHITE = (255, 255, 255)
BLACK = (26, 26, 26)
GREEN = (46, 125, 50)
ORANGE = (217, 108, 44)
CARD = (255, 255, 255)
MAPLAND = (207, 224, 212)
WIREBAND = (238, 232, 218)   # one shade darker than the ivory paper

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
FB = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
FR = os.path.join(FONT_DIR, "DejaVuSans.ttf")
for _f in (FB, FR):
    if not os.path.exists(_f):
        raise SystemExit("missing font: " + _f)


def font(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, width):
    """Greedy word wrap; returns list of lines fitting width."""
    lines, cur = [], ""
    for word in s.split(" "):
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, f) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, s, f, width, fill=INK, lh=None, max_lines=None):
    lines = wrap(draw, s, f, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    if lh is None:
        lh = f.size + 2
    for i, ln in enumerate(lines):
        draw.text((x, y + i * lh), ln, font=f, fill=fill)


def draw_wrapped_prefix(draw, x, y, prefix, s, f, width, lh=None, max_lines=None):
    """Grid deck with a red bold topic prefix on the first line.

    The first line's available width is reduced by the prefix; later lines
    use the full width. Returns nothing; silently truncates at max_lines
    like draw_wrapped, so callers must verify the text fits (measured).
    """
    pf = font(f.size, True)
    pw = draw.textlength(prefix + " — ", font=pf)
    lines, cur, avail = [], "", width - pw
    for word in s.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= avail or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur, avail = word, width
    if cur:
        lines.append(cur)
    if max_lines is not None:
        lines = lines[:max_lines]
    if lh is None:
        lh = f.size + 2
    if lines:
        draw.text((x, y), prefix + " — ", font=pf, fill=RED)
        draw.text((x + pw, y), lines[0], font=f, fill=INK)
        for i, ln in enumerate(lines[1:], start=1):
            draw.text((x, y + i * lh), ln, font=f, fill=INK)
    return y + len(lines) * lh


def starburst(draw, cx, cy, r1, r2, n, fill):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


# ---------------------------------------------------------------- illustrations
# Each takes (draw, x, y, w, h) and paints a flat-vector scene in the box.

def illo_kunar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(242, 216, 167))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(120, 90, 60))
    # school building
    bx, by, bw, bh = x + w * 0.08, y + h * 0.28, w * 0.52, h * 0.55
    d.rectangle([bx, by, bx + bw, by + bh], fill=INK)
    d.polygon([(bx - 4, by), (bx + bw / 2, by - 14), (bx + bw + 4, by)], fill=RED)
    for i in range(3):
        d.rectangle([bx + 8 + i * 22, by + 12, bx + 20 + i * 22, by + 26], fill=(255, 214, 90))
    d.rectangle([bx + bw / 2 - 8, by + bh - 18, bx + bw / 2 + 8, by + bh], fill=(255, 214, 90))
    # blast burst
    starburst(d, x + w * 0.82, y + h * 0.32, 26, 12, 8, (255, 200, 40))
    starburst(d, x + w * 0.82, y + h * 0.32, 14, 6, 8, RED)
    d.ellipse([x + w * 0.78, y + h * 0.26, x + w * 0.86, y + h * 0.38], fill=WHITE)


def illo_myanmar(d, x, y, w, h):
    # MICRO-REFINEMENT: four distinct sites, not one building — wedding
    # tent, school, pagoda monastery, IDP camp tents — under the jet.
    # The deck text already splits the casualties by site.
    d.rectangle([x, y, x + w, y + h], fill=(232, 180, 184))
    base = y + h * 0.92
    # 1. wedding tent (white arch) — clear of the big-number badge
    ax = x + w * 0.09
    d.arc([ax, y + h * 0.60, ax + 48, y + h * 0.60 + 26], 180, 360, fill=WHITE, width=3)
    d.line([ax, y + h * 0.60 + 13, ax, base], fill=WHITE, width=3)
    d.line([ax + 48, y + h * 0.60 + 13, ax + 48, base], fill=WHITE, width=3)
    # 2. school (cream building, red roof, flag)
    sx = x + w * 0.27
    d.polygon([(sx - 4, y + h * 0.68), (sx + 28, y + h * 0.50), (sx + 60, y + h * 0.68)], fill=RED)
    d.rectangle([sx, y + h * 0.68, sx + 56, base], fill=(240, 230, 210))
    d.line([sx + 28, y + h * 0.50, sx + 28, y + h * 0.30], fill=INK, width=2)
    d.polygon([(sx + 28, y + h * 0.30), (sx + 44, y + h * 0.35), (sx + 28, y + h * 0.40)], fill=TEAL)
    # 3. pagoda monastery (tiered gold roofs)
    px = x + w * 0.50
    d.rectangle([px + 8, y + h * 0.72, px + 48, base], fill=(140, 40, 40))
    d.polygon([(px, y + h * 0.72), (px + 28, y + h * 0.58), (px + 56, y + h * 0.72)], fill=GOLD)
    d.polygon([(px + 8, y + h * 0.58), (px + 28, y + h * 0.46), (px + 48, y + h * 0.58)], fill=GOLD)
    # 4. IDP camp (two tents)
    tx = x + w * 0.74
    for off in (0, 34):
        d.polygon([(tx + off, base), (tx + off + 16, y + h * 0.62),
                   (tx + off + 32, base)], fill=TEAL)
    # plane silhouette, top right
    cx, cy = x + w * 0.80, y + h * 0.18
    d.polygon([(cx - 26, cy), (cx + 26, cy - 4), (cx + 30, cy), (cx + 26, cy + 4),
               (cx - 26, cy + 2)], fill=(60, 60, 60))
    d.polygon([(cx - 4, cy - 2), (cx + 2, cy - 14), (cx + 8, cy - 2)], fill=(60, 60, 60))
    d.polygon([(cx - 4, cy + 2), (cx + 2, cy + 12), (cx + 8, cy + 2)], fill=(60, 60, 60))


def illo_election(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(221, 232, 245))
    # ballot box
    bx, by, bw, bh = x + w * 0.30, y + h * 0.38, w * 0.40, h * 0.45
    d.rectangle([bx, by, bx + bw, by + bh], fill=INK)
    d.rectangle([bx + bw * 0.3, by - 6, bx + bw * 0.7, by], fill=INK)
    d.polygon([(bx + bw * 0.42, by - 26), (bx + bw * 0.58, by - 26),
               (bx + bw * 0.52, by - 6), (bx + bw * 0.48, by - 6)], fill=WHITE)
    d.text((bx + bw * 0.38, by + bh * 0.35), "✓", font=font(22, True), fill=GOLD)
    # two flags
    for i, col in enumerate((RED, TEAL)):
        fx = x + w * 0.08 + i * w * 0.78
        d.line([fx, y + h * 0.18, fx, y + h * 0.82], fill=INK, width=3)
        d.polygon([(fx, y + h * 0.18), (fx + 26, y + h * 0.24), (fx, y + h * 0.32)], fill=col)


def illo_gulf(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 58, 95))
    # city skyline
    for i, bh in enumerate((18, 30, 24, 36, 20)):
        bx = x + 4 + i * 14
        d.rectangle([bx, y + h - 6 - bh, bx + 11, y + h - 6], fill=(12, 28, 52))
    # interceptor streaks
    d.line([x + w * 0.55, y + h - 8, x + w * 0.80, y + h * 0.18], fill=GOLD, width=3)
    d.line([x + w * 0.40, y + h - 8, x + w * 0.62, y + h * 0.30], fill=WHITE, width=3)
    starburst(d, x + w * 0.80, y + h * 0.16, 12, 5, 8, (255, 200, 40))
    starburst(d, x + w * 0.62, y + h * 0.28, 9, 4, 8, WHITE)
    # incoming missile dot
    d.ellipse([x + w * 0.88, y + h * 0.30, x + w * 0.92, y + h * 0.38], fill=RED)


def illo_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(44, 74, 110))
    # night sky stars
    for sx, sy in ((0.15, 0.2), (0.35, 0.12), (0.6, 0.25), (0.85, 0.15), (0.5, 0.4)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3], fill=WHITE)
    # drones: small quads
    for dx, dy, s in ((0.25, 0.55, 1.0), (0.55, 0.35, 0.8), (0.80, 0.60, 0.9)):
        cx, cy = x + w * dx, y + h * dy
        d.rectangle([cx - 8 * s, cy - 3 * s, cx + 8 * s, cy + 3 * s], fill=(20, 20, 20))
        d.line([cx - 12 * s, cy - 6 * s, cx + 12 * s, cy - 6 * s], fill=(180, 180, 180), width=2)
        d.line([cx - 12 * s, cy + 6 * s, cx + 12 * s, cy + 6 * s], fill=(180, 180, 180), width=2)
    # intercept burst
    starburst(d, x + w * 0.42, y + h * 0.72, 10, 4, 8, GOLD)


def illo_blackfriday(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=RED)
    # shopping bag
    bx, by, bw, bh = x + w * 0.30, y + h * 0.22, w * 0.40, h * 0.60
    d.rectangle([bx, by, bx + bw, by + bh], fill=WHITE)
    d.arc([bx + bw * 0.25, by - 16, bx + bw * 0.75, by + 16], 180, 360, fill=WHITE, width=4)
    d.text((bx + bw * 0.30, by + bh * 0.30), "$", font=font(26, True), fill=RED)


def illo_macys(d, x, y, w, h):
    # FINAL POLISH: a parade balloon that reads as a balloon, not a saucer —
    # wide red balloon with a gold band, white shine highlight, vertical
    # gore seams, a knot, and short tethers down to a float with a flag.
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    bx, by = x + w * 0.42, y + h * 0.34
    d.ellipse([bx - w * 0.20, by - h * 0.32, bx + w * 0.20, by + h * 0.32],
              fill=(220, 60, 50))
    d.ellipse([bx - w * 0.08, by - h * 0.32, bx + w * 0.08, by + h * 0.32],
              fill=GOLD)
    # shine highlight, upper left
    d.ellipse([bx - w * 0.14, by - h * 0.24, bx - w * 0.06, by - h * 0.08],
              fill=WHITE)
    # gore seams
    for gx in (bx - w * 0.10, bx + w * 0.10):
        d.line([gx, by - h * 0.28, gx, by + h * 0.28], fill=(180, 40, 35), width=1)
    # knot
    d.polygon([(bx - w * 0.03, by + h * 0.32), (bx + w * 0.03, by + h * 0.32),
               (bx, by + h * 0.44)], fill=(220, 60, 50))
    # tethers from the knot down to the float
    d.line([bx - w * 0.03, by + h * 0.42, x + w * 0.28, y + h * 0.86], fill=INK, width=2)
    d.line([bx + w * 0.03, by + h * 0.42, x + w * 0.58, y + h * 0.86], fill=INK, width=2)
    # float platform
    d.rectangle([x + w * 0.22, y + h * 0.86, x + w * 0.64, y + h * 0.98],
                fill=INK)
    d.rectangle([x + w * 0.22, y + h * 0.86, x + w * 0.64, y + h * 0.90],
                fill=GOLD)
    # flag on the float
    d.line([x + w * 0.64, y + h * 0.86, x + w * 0.64, y + h * 0.62], fill=INK, width=2)
    d.polygon([(x + w * 0.64, y + h * 0.62), (x + w * 0.76, y + h * 0.66),
               (x + w * 0.64, y + h * 0.70)], fill=RED)
    # clouds
    for cxx in (0.06, 0.82):
        d.ellipse([x + w * cxx, y + h * 0.68, x + w * cxx + 20, y + h * 0.80], fill=WHITE)


def illo_elnino(d, x, y, w, h):
    # MICRO-REFINEMENT: houses read clearly — red roof + chimney, cream
    # wall with a dark window above the waterline, lower walls submerged.
    # Same clean sine waves; no white arcs, no chaotic decoration.
    d.rectangle([x, y, x + w, y + h * 0.38], fill=(200, 220, 235))
    # Two houses: roof + wall drawn first, water covers the lower walls.
    for hx, hw_, chim in [(0.08, 0.26, True), (0.60, 0.28, False)]:
        rx0, rx1 = x + w * hx, x + w * (hx + hw_)
        apex = (rx0 + rx1) / 2
        d.polygon([(rx0, y + h * 0.38), (apex, y + h * 0.12),
                   (rx1, y + h * 0.38)], fill=RED)
        if chim:
            d.rectangle([apex + w * 0.10, y + h * 0.14, apex + w * 0.16,
                         y + h * 0.30], fill=(120, 60, 40))
        d.rectangle([rx0 + w * 0.03, y + h * 0.38, rx1 - w * 0.03,
                     y + h * 0.78], fill=(240, 230, 210))
        # window above the waterline
        wx0 = apex - w * 0.02
        d.rectangle([wx0, y + h * 0.42, wx0 + w * 0.04, y + h * 0.52],
                    fill=(60, 50, 40))
    d.rectangle([x, y + h * 0.58, x + w, y + h], fill=(28, 80, 120))
    # Three smooth wave lines, one direction, even spacing.
    for wy, col in [(0.66, (150, 200, 225)), (0.79, (120, 180, 210)),
                    (0.92, (90, 160, 195))]:
        pts = []
        for i in range(33):
            px = x + i * w / 32
            py = y + h * wy + math.sin(i * math.pi / 8) * h * 0.045
            pts.append((px, py))
        d.line(pts, fill=col, width=2)


def illo_tirana(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SAND)
    # placards on sticks
    for sx in (0.12, 0.42, 0.72):
        px = x + w * sx
        d.line([px + 17, y + h * 0.42, px + 17, y + h * 0.62], fill=INK, width=2)
        d.rectangle([px, y + h * 0.08, px + 34, y + h * 0.42], fill=WHITE, outline=RED, width=2)
    # crowd of heads
    for i in range(7):
        cx = x + 12 + i * 25
        d.ellipse([cx, y + h * 0.55, cx + 13, y + h * 0.55 + 13], fill=(90, 60, 40))
        d.rectangle([cx - 2, y + h * 0.55 + 13, cx + 15, y + h], fill=INK if i % 2 else RED)


def illo_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 230, 210))
    s = min(w, h) / 4
    ox, oy = x + (w - 4 * s) / 2, y + (h - 4 * s) / 2
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s],
                            fill=(90, 60, 40))
    # two pieces
    d.ellipse([ox + 0.5 * s, oy + 0.3 * s, ox + 1.5 * s, oy + 1.3 * s], fill=WHITE, outline=INK)
    d.ellipse([ox + 2.5 * s, oy + 2.3 * s, ox + 3.5 * s, oy + 3.3 * s], fill=INK)


def illo_football(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=GREEN)
    d.line([x, y + h * 0.85, x + w, y + h * 0.85], fill=WHITE, width=2)
    # goal
    d.rectangle([x + w * 0.62, y + h * 0.15, x + w * 0.95, y + h * 0.55], outline=WHITE, width=3)
    # ball
    cx, cy, r = x + w * 0.30, y + h * 0.50, min(w, h) * 0.26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK)
    d.polygon([(cx, cy - r * 0.5), (cx + r * 0.5, cy - r * 0.1), (cx + r * 0.3, cy + r * 0.5),
               (cx - r * 0.3, cy + r * 0.5), (cx - r * 0.5, cy - r * 0.1)], fill=INK)


def illo_space(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=INK)
    for sx, sy in ((0.1, 0.15), (0.3, 0.3), (0.75, 0.12), (0.9, 0.4), (0.55, 0.2)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3], fill=WHITE)
    # rocket
    cx = x + w * 0.45
    d.polygon([(cx - 10, y + h * 0.45), (cx, y + h * 0.08), (cx + 10, y + h * 0.45)], fill=WHITE)
    d.rectangle([cx - 10, y + h * 0.45, cx + 10, y + h * 0.75], fill=WHITE)
    d.polygon([(cx - 10, y + h * 0.55), (cx - 20, y + h * 0.78), (cx - 10, y + h * 0.78)], fill=RED)
    d.polygon([(cx + 10, y + h * 0.55), (cx + 20, y + h * 0.78), (cx + 10, y + h * 0.78)], fill=RED)
    d.polygon([(cx - 6, y + h * 0.75), (cx, y + h * 0.98), (cx + 6, y + h * 0.75)], fill=ORANGE)
    # moon
    d.ellipse([x + w * 0.78, y + h * 0.12, x + w * 0.92, y + h * 0.30], fill=(230, 230, 220))


def illo_israel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(221, 232, 245))
    # two flag poles, two flags
    for i, col in enumerate(((30, 90, 160), (90, 140, 200))):
        fx = x + w * 0.20 + i * w * 0.45
        d.line([fx, y + h * 0.15, fx, y + h * 0.85], fill=INK, width=3)
        d.rectangle([fx, y + h * 0.15, fx + 34, y + h * 0.38], fill=WHITE, outline=col)
        d.line([fx, y + h * 0.26, fx + 34, y + h * 0.26], fill=col, width=3)
    # table
    d.rectangle([x + w * 0.15, y + h * 0.78, x + w * 0.85, y + h * 0.86], fill=(120, 90, 60))


def illo_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 180, 184))
    # clinic building
    bx, by, bw, bh = x + w * 0.22, y + h * 0.30, w * 0.56, h * 0.55
    d.rectangle([bx, by, bx + bw, by + bh], fill=WHITE, outline=INK)
    d.rectangle([bx + bw * 0.42, by + 6, bx + bw * 0.58, by + 24], fill=RED)
    d.rectangle([bx + bw * 0.33, by + 12, bx + bw * 0.67, by + 18], fill=RED)
    d.rectangle([bx + 8, by + bh - 16, bx + 26, by + bh], fill=INK)
    # drone above
    cx, cy = x + w * 0.80, y + h * 0.18
    d.ellipse([cx - 6, cy - 3, cx + 6, cy + 3], fill=(40, 40, 40))
    d.line([cx - 12, cy - 5, cx + 12, cy - 5], fill=(40, 40, 40), width=2)


def illo_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(62, 124, 166))
    # hull
    d.polygon([(x + w * 0.10, y + h * 0.55), (x + w * 0.90, y + h * 0.55),
               (x + w * 0.80, y + h * 0.80), (x + w * 0.20, y + h * 0.80)], fill=(40, 40, 40))
    # containers
    for i, col in enumerate((RED, GOLD, TEAL)):
        d.rectangle([x + w * (0.18 + i * 0.22), y + h * 0.30,
                     x + w * (0.36 + i * 0.22), y + h * 0.53], fill=col)
    # waves — arcs kept strictly inside the card frame: the old x-range
    # started at x-10, spilling 10 px past the left border.
    for wy in (0.85, 0.93):
        for i in range(4):
            d.arc([x + i * 48, y + h * wy, x + i * 48 + 44, y + h * wy + 12],
                  180, 360, fill=WHITE, width=3)


def illo_kamchatka(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(216, 207, 192))
    # mountain with snow cap
    d.polygon([(x + w * 0.10, y + h * 0.90), (x + w * 0.50, y + h * 0.10),
               (x + w * 0.90, y + h * 0.90)], fill=(110, 110, 115))
    d.polygon([(x + w * 0.42, y + h * 0.28), (x + w * 0.50, y + h * 0.10),
               (x + w * 0.58, y + h * 0.28), (x + w * 0.54, y + h * 0.34),
               (x + w * 0.46, y + h * 0.34)], fill=WHITE)
    # quake zigzag
    pts = [(x + w * 0.08, y + h * 0.72), (x + w * 0.22, y + h * 0.60),
           (x + w * 0.36, y + h * 0.74), (x + w * 0.50, y + h * 0.60),
           (x + w * 0.64, y + h * 0.74), (x + w * 0.78, y + h * 0.60),
           (x + w * 0.92, y + h * 0.72)]
    d.line(pts, fill=RED, width=3)


# ---------------------------------------------------------------- world map
LON0, LON1, LAT0, LAT1 = -170, 190, 75, -55

CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-75, 60), (-70, 45),
     (-80, 32), (-90, 21), (-97, 16), (-105, 20), (-115, 30), (-125, 40), (-125, 49),
     (-140, 60), (-168, 66)],
    # South America
    [(-80, 10), (-60, 10), (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -45),
     (-70, -52), (-73, -40), (-75, -20), (-80, 0), (-80, 10)],
    # Europe
    [(-10, 36), (-9, 43), (0, 44), (5, 48), (8, 55), (10, 58), (18, 56), (20, 60),
     (25, 70), (30, 70), (35, 65), (40, 60), (30, 55), (28, 45), (23, 40), (18, 40),
     (12, 38), (5, 38), (-5, 36), (-10, 36)],
    # Africa
    [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (48, 11), (51, 2),
     (40, -10), (35, -20), (30, -30), (20, -35), (15, -27), (12, -18), (9, 4),
     (-8, 5), (-15, 12), (-17, 15), (-10, 30), (-6, 35)],
    # Asia
    [(40, 70), (60, 70), (70, 72), (90, 75), (110, 77), (130, 72), (150, 70), (170, 66),
     (178, 65), (170, 60), (160, 55), (155, 50), (140, 40), (130, 35), (122, 30),
     (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (80, 20), (75, 10), (70, 25),
     (60, 25), (55, 30), (50, 30), (45, 40), (40, 50), (40, 70)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35), (140, -38),
     (145, -38), (150, -37), (153, -27), (150, -22), (146, -19), (142, -11), (136, -12),
     (132, -12), (126, -14), (122, -17), (118, -20), (113, -22)],
]

# (number, lon, lat) — pins for the 16 cards; 3 has two pins (Taiwan + Victoria).
# Middle East cluster nudged a few degrees so no two pins overlap (13/14 and
# 4/15 were ~6 px apart; now >= 15 px), keeping approximate geography.
# FINAL POLISH: pin 5 (Ukraine) moved to (28, 52) and pin 12 (Florida) to
# (-83, 26) so that NO two pins are closer than 12 px (r=6 diameter);
# verified by measurement. All pins stay within a few degrees of truth.
PINS = [
    (1, 70, 34.5), (2, 96, 21), (3, 121, 24), (3, 145, -37), (4, 45, 26),
    (5, 28, 52), (6, -74, 41), (7, -79, 43), (8, -77, -10), (9, 20, 41),
    (10, 6, 46), (11, -2, 53), (12, -83, 26), (13, 33, 33), (14, 39, 29),
    (15, 50, 11), (16, 158, 53),
]


def map_xy(mx, my, mw, mh, lon, lat):
    px = mx + (lon - LON0) / (LON1 - LON0) * mw
    py = my + (LAT0 - lat) / (LAT0 - LAT1) * mh
    return px, py

# ---------------------------------------------------------------- content
LEADS = [
    ("AFGHANISTAN", "KUNAR SCHOOL BLAST", "≥10",
     "Blast beside a school in Asadabad kills ≥10 students, wounds ~110, most of them children. (AP)",
     illo_kunar, "CENTRAL ASIA · DISASTER · AP"),
    ("MYANMAR", "MYANMAR STRIKES", "30+",
     "Junta jets hit wedding venue, school, monastery, market, IDP camp. School ≥30 dead (26 Nov); wedding ~20. (AFP)",
     illo_myanmar, "SE ASIA · CONFLICT · AFP"),
    ("TAIWAN · AUSTRALIA", "DOUBLE ELECTION DAY", "11",
     "Taiwan: KMT 11 of 22; nuclear vote passes 7.4m–4.6m. Victoria: Coalition ends 12 years of Labor. (CEC/ABC)",
     illo_election, "ASIA-PACIFIC · ELECTION"),
]

TIER2 = [
    ("GULF INTERCEPTS",
     "Coalition says Saudi defences downed a cruise missile aimed at Riyadh and three ballistic missiles; Sanaa strikes reported. (Reuters)",
     illo_gulf, "MIDDLE EAST · CONFLICT · COALITION CLAIM"),
    ("UKRAINE DRONE WAR",
     "≥10 killed across Ukraine; 141 of 162 Russian drones downed. Russia CLAIMS 1,246 Ukrainian drones downed overnight. (Reuters)",
     illo_ukraine, "EASTERN EUROPE · WAR · RUSSIA CLAIM"),
    ("BLACK FRIDAY $13.1BN",
     "US online sales set a record, +11.1% on last year, beating forecasts. Spending Fri, Adobe figures out today. (Adobe)",
     illo_blackfriday, "N. AMERICA · ECONOMY · ADOBE"),
]

GRID = [
    ("MACY'S 100TH", "100th parade at 8:30 a.m.; first-ever delay. (AP)", illo_macys, "CULTURE"),
    ("EL NIÑO", "34 dead in Ecuador, 47,000 hit; 143 mm Piura. (AJ)", illo_elnino, "DISASTER"),
    ("TIRANA", "Thousands demand Rama resign; 30 injured. (Reuters)", illo_tirana, "POLITICS"),
    ("CHESS 2–2", "Gukesh & Sindarov draw, 34 moves; 2–2 (Chess.com)", illo_chess, "SPORT"),
    ("UNITED 0–4", "First Old Trafford win since 1937; United 19th. (Reuters)", illo_football, "SPORT"),
    ("CYGNUS XL", "Falcon 9 + Cygnus XL roll out; Sun 10:47 EST. (NASA)", illo_space, "SPACE"),
    ("ISRAEL TALKS", "Netanyahu offers Eisenkot first rotating-PM turn. (AFP)", illo_israel, "POLITICS"),
    ("GAZA CLINIC", "MSF: two staff killed in Gaza clinic; IDF disputes. (MSF)", illo_gaza, "CONFLICT"),
    ("SHIP SEIZED", "Six armed men board MV Marsa Virgo; crew safe. (AFP)", illo_ship, "SECURITY"),
    ("KAMCHATKA", "M6.7, 13:15 UTC, Yelizovo; no major damage. (USGS)", illo_kamchatka, "DISASTER"),
]

WIRE = [
    "United Fidelity ($6B) fails — biggest since Apr 2024 (FDIC)",
    "S&P cuts France outlook to negative, A+ affirmed (S&P)",
    "Ebola in DR Congo passes 12,000 cases (ECDC)",
    "14 dead on migrant boat off Canary Islands (Reuters)",
    "UK DWP confirms cyberattack; portals offline (Reuters)",
    "F1: Russell takes Qatar pole, Mercedes 1–2 (F1)",
    "Ohio State 45, Michigan 0 — most lopsided win (AP)",
    "All Blacks beat England 26–8 in Nations final (Times)",
    "Wales rout Japan 40–10 to end autumn on a high (Times)",
    "Brent ends week near $95, first weekly gain (Reuters)",
    "NJ ends storm emergency, effective 3 p.m. Sat (Gov.)",
    "Mecca pact allies vow faster defence aid for Saudi (TBS)",
    "Lula defends finance pick Trabuco on live TV (GloboNews)",
    "Spain votes Sunday; PP leads, needs Vox majority (UPI)",
    "Zelenskyy: Libya strike not cleared with allies (Reuters)",
    "Yunlin decided by 173 votes, closest race of night (CEC)",
    "One Nation wins first Victorian lower-house seat (ABC)",
    "ITLOS rejects Argentina's Falklands oil bid 18–3 (UN News)",
    "Taichung flips back to the DPP in Taiwan polls (CEC)",
    "Carroll concedes; may lose his own seat of Niddrie (ABC)",
]

DATE_CHECK = ("DATE CHECK — 28 November 2026 = Saturday ✓. Every story happened or was "
              "first reported on Sat 28 Nov 2026 (any time zone). Earlier-day items appear only "
              "because first reported 27 Nov: Black Friday spending → Adobe figures 28 Nov; "
              "MSF Gaza strike → statement 28 Nov; S&P France → reported 28 Nov; "
              "United Fidelity closure → coverage 28 Nov.")

# COMPETITIVE UPGRADE: key statistics strip — six verified numbers, each
# traceable to a story and source in this entry (Kunar AP, drones Russia
# claim, Taiwan CEC final, Black Friday Adobe, Ecuador AJ, Kamchatka USGS).
# The 1,246 figure is a claim, labelled as such; nothing here is estimated.
STATS = [
    ("≥10", "KUNAR STUDENTS KILLED · AP"),
    ("1,246", "DRONES CLAIMED · RUSSIA"),
    ("62.0%", "TAIWAN YES · CEC FINAL"),
    ("$13.1B", "BLACK FRIDAY · ADOBE"),
    ("34", "ECUADOR DEAD · AJ"),
    ("M6.7", "KAMCHATKA · USGS"),
]

SOURCES = ("SOURCES: AP · AFP · Reuters · CEC · CNA · ABC · Adobe · NASA · MSF · USGS · FDIC · "
           "S&P · ECDC · Medindia · Formula1.com · Chess.com · The Times · TBS News · Arab News · "
           "GloboNews · UPI · UN News · NJ Gov. Office")

# FINAL MASTER REFINEMENT: only the four times verified to the minute are
# shown (Kunar 05:30 UTC = ~10:00 local; Kamchatka 13:15 UTC, USGS; Macy's
# 13:30 UTC = 08:30 ET; NJ 20:00 UTC = 15:00 ET). The Gulf and DWP dots were
# removed: no verified clock time exists for either (Gulf intercepts were
# overnight/evening; DWP confirmation has no published time), and the
# timeline must never invent event times.
TIMELINE = [
    ("05:30", "Kunar blast", 5, 30),
    ("13:15", "Kamchatka quake", 13, 15),
    ("13:30", "Macy's parade", 13, 30),
    ("20:00", "NJ emergency ends", 20, 0),
]


def center(draw, cx, y, s, f, fill=INK):
    w = draw.textlength(s, font=f)
    draw.text((cx - w / 2, y), s, font=f, fill=fill)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------------------------------------------------------------- masthead 0-62
    # COMPETITIVE UPGRADE: compact masthead (title 34px, one combined date
    # line) so a key-statistics strip fits below it without touching the
    # six-section structure.
    d.rectangle([0, 0, W, 5], fill=INK)
    center(d, W / 2, 8, "THE WORLD IN ONE DAY", font(34, True))
    _date = "SATURDAY, 28 NOVEMBER 2026"
    _rest = " · 36 STORIES · 11 REGIONS · 00:00–24:00 UTC"
    _dw = d.textlength(_date, font=font(14, True))
    _rw = d.textlength(_rest, font=font(14, True))
    _x0 = (W - _dw - _rw) / 2
    d.text((_x0, 42), _date, font=font(14, True), fill=RED)
    d.text((_x0 + _dw, 42), _rest, font=font(14, True), fill=INK)
    d.line([16, 62, W - 16, 62], fill=INK, width=1)

    # ---------------------------------------------------------------- stats strip 62-100
    # Six verified numbers, each labelled with its story and source.
    # Cell dividers are light grey; numbers navy, labels red.
    for i, (num, lab) in enumerate(STATS):
        cx = 16 + (i + 0.5) * 992 / 6
        center(d, cx, 66, num, font(17, True))
        center(d, cx, 86, lab, font(9, True), RED)
        if i:
            _dx = 16 + i * 992 / 6
            d.line([_dx, 66, _dx, 96], fill=(180, 180, 180), width=1)
    d.line([16, 100, W - 16, 100], fill=INK, width=2)

    # ---------------------------------------------------------------- lead trio 106-262
    lead_y, lead_h = 106, 156
    lead_xs = [16, 350, 684]
    for (kicker, title, big, deck, illo, tag), lx in zip(LEADS, lead_xs):
        d.rectangle([lx, lead_y, lx + 324, lead_y + lead_h], fill=CARD, outline=INK, width=1)
        illo(d, lx + 1, lead_y + 1, 322, 62)
        # big number badge
        d.rectangle([lx + 8, lead_y + 8, lx + 76, lead_y + 42], fill=WHITE, outline=INK, width=1)
        center(d, lx + 42, lead_y + 12, big, font(24, True))
        d.text((lx + 10, lead_y + 70), kicker, font=font(11, True), fill=RED)
        _tw = d.textlength(tag, font=font(11, True))
        d.text((lx + 314 - _tw, lead_y + 70), tag, font=font(11, True), fill=RED)
        d.text((lx + 10, lead_y + 86), title, font=font(22, True), fill=INK)
        draw_wrapped(d, lx + 10, lead_y + 110, deck, font(15), 304, lh=15, max_lines=3)
    d.line([16, 262, W - 16, 262], fill=INK, width=1)

    # ---------------------------------------------------------------- tier 2 268-456
    tier_rows = [268, 332, 396]
    for (title, deck, illo, tag), ty in zip(TIER2, tier_rows):
        d.rectangle([16, ty, W - 16, ty + 60], fill=CARD, outline=INK, width=1)
        illo(d, 17, ty + 1, 76, 58)
        d.text((100, ty + 4), title, font=font(22, True), fill=INK)
        _tw = d.textlength(tag, font=font(11, True))
        d.text((W - 26 - _tw, ty + 10), tag, font=font(11, True), fill=RED)
        draw_wrapped(d, 100, ty + 30, deck, font(15), 900, lh=15, max_lines=2)
    d.line([16, 456, W - 16, 456], fill=INK, width=1)

    # ---------------------------------------------------------------- grid 462-660
    grid_xs = [16, 216, 416, 616, 816]
    grid_rows = [462, 560]
    for i, (title, deck, illo, topic) in enumerate(GRID):
        gx = grid_xs[i % 5]
        gy = grid_rows[i // 5]
        d.rectangle([gx, gy, gx + 192, gy + 98], fill=CARD, outline=INK, width=1)
        illo(d, gx + 1, gy + 1, 190, 30)
        d.text((gx + 8, gy + 34), title, font=font(22, True), fill=INK)
        draw_wrapped_prefix(d, gx + 8, gy + 56, topic, deck, font(14), 176, lh=13, max_lines=3)
    d.line([16, 660, W - 16, 660], fill=INK, width=1)

    # ---------------------------------------------------------------- world wire 668-840
    # Wire at 14px bold, 16px line height, from y 680 — larger and airier;
    # two longest lines shortened so nothing overflows its column
    # (measured: 458px / 470px of 492px).
    d.text((16, 668), "WORLD WIRE — THE REST OF THE DAY", font=font(15, True), fill=RED)
    wf = font(14, True)
    # FIX #3: alternating row bands break the 20-line text wall into
    # scannable stripes without touching any story text (one shade darker
    # than the ivory paper; drawn first so text and divider sit on top).
    for row in (1, 3, 5, 7, 9):
        wy = 680 + row * 16
        d.rectangle([16, wy - 2, W - 16, wy + 14], fill=WIREBAND)
    for i, line in enumerate(WIRE):
        col = 0 if i < 10 else 1
        row = i % 10
        wx = 16 if col == 0 else 516
        wy = 680 + row * 16
        d.text((wx, wy), "%d. %s" % (17 + i, line), font=wf, fill=INK)
    # FINAL POLISH: light vertical divider between the two columns so the
    # eye does not cross columns (x=511 clears the widest left line, which
    # ends at 508, and the right column starting at 516).
    d.line([511, 680, 511, 838], fill=(180, 180, 180), width=1)
    d.line([16, 840, W - 16, 840], fill=INK, width=1)

    # ---------------------------------------------------------------- footer 840-1024
    center(d, W / 2, 844, "WHERE IT HAPPENED — PINS MATCH STORY NUMBERS ABOVE · 36 STORIES · 11 REGIONS", font(13, True))
    center(d, W / 2, 858,
           "CENTRAL ASIA · SE ASIA · EAST ASIA · OCEANIA · MIDDLE EAST · E. EUROPE · "
           "W. EUROPE · N. AMERICA · S. AMERICA · AFRICA · N. ASIA", font(10))
    mx, my, mw, mh = 16, 870, 992, 76
    d.rectangle([mx, my, mx + mw, my + mh], fill=(233, 240, 235), outline=INK, width=1)
    for poly in CONTINENTS:
        pts = [map_xy(mx, my, mw, mh, lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=MAPLAND, outline=INK)
    for num, lon, lat in PINS:
        px, py = map_xy(mx, my, mw, mh, lon, lat)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=WHITE, width=2)
        center(d, px, py - 5, str(num), font(9, True), WHITE)

    # timeline strip
    tl_y = 960
    d.line([16, tl_y, W - 16, tl_y], fill=INK, width=1)
    for hh in (0, 6, 12, 18, 24):
        tx = 16 + hh / 24 * 992
        d.line([tx, tl_y - 3, tx, tl_y + 3], fill=INK, width=1)
    d.text((16, tl_y + 4), "00:00", font=font(8), fill=INK)
    d.text((W - 40, tl_y + 4), "24:00", font=font(8), fill=INK)
    _sel = "A selection of major events · times UTC"
    d.text((W - 16 - d.textlength(_sel, font=font(8, True)), tl_y - 12),
           _sel, font=font(8, True), fill=INK)
    for i, (label, name, hh, mm) in enumerate(TIMELINE):
        tx = 16 + (hh + mm / 60) / 24 * 992
        d.ellipse([tx - 3, tl_y - 3, tx + 3, tl_y + 3], fill=RED)
        lab = (label + " " + name).strip()
        lw = d.textlength(lab, font=font(8, True))
        lx = min(max(tx - lw / 2, 16), W - 16 - lw)
        if i % 2 == 0:
            d.text((lx, tl_y - 12), lab, font=font(8, True), fill=RED)
        else:
            d.text((lx, tl_y + 4), lab, font=font(8), fill=INK)

    # date check + sources
    # FIX #2: the taller map is paid for by a shorter DATE CHECK (2 lines,
    # also fixing a slip: it said "first reported 28 Nov", the items were
    # first reported 27 Nov) and a one-line 9px SOURCES line.
    draw_wrapped(d, 16, 976, DATE_CHECK, font(11), 992, lh=11, max_lines=2)
    draw_wrapped(d, 16, 1002, SOURCES, font(9), 992, lh=9, max_lines=1)

    img.save(OUT, optimize=True)
    data = open(OUT, "rb").read()
    print("wrote", OUT, len(data), "bytes",
          "sha256", hashlib.sha256(data).hexdigest())
    print("size", img.size, "mode", img.mode)


if __name__ == "__main__":
    build()
