# The World in One Day — news-image-20261128

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/agusg28/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/agusg28/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

A flat-vector newspaper front page summing up **Saturday 28 November 2026**
in one 1024×1024 PNG: **36 stories · 11 regions · 00:00–24:00 UTC**.

- Lead trio: Kunar school blast, Myanmar wedding-venue airstrikes, double
  election day (Taiwan + Victoria).
- Tier 2: Gulf Saturday intercepts, Ukraine drone war, Black Friday $13.1BN.
- Grid + WORLD WIRE digest: 36 verified stories in total, every one happened
  or was first reported on Sat 28 Nov 2026 (any time zone). See
  `sources.json` for the story → outlet → date record.
- Footer: world map with numbered pins, a UTC timeline strip, a DATE CHECK
  panel, and a sources line listing only outlets actually used.

FINAL MASTER REFINEMENT (29 Nov): the El Niño flood illustration was redrawn
(clean sine wave lines, houses half-submerged); the timeline keeps only its
four verified clock times and is labelled a selection of major events; the
Middle East map pins were nudged so none overlap. All 36 stories were
re-audited (Taiwan CEC final counts, Cygnus pad arrival vs launch, Gulf
attribution, Myanmar casualty split, France outlook vs recession); no
headline or figure changed. The 6-panel variant is kept in
`~/workspace/makefun/news-image-20261128-6panel/` (local backup only).

FINAL MICRO-REFINEMENT (29 Nov): El Niño houses made clearly readable
(roof + chimney, window above the waterline); Macy's turkey replaced by a
parade balloon on tethers over a float; Myanmar shows four distinct sites
(wedding tent, school, pagoda monastery, camp tents); WORLD WIRE at 14px
bold with 16px line height; Gulf deck reworded with the coalition
attribution first; map header states the pins match the story numbers
above, pin numbers at 9px with a thicker outline. Taiwan referendum
figures re-verified against the complete CEC count (7,434,677 yes vs
4,557,768 no, all 18,248 stations; KMT 11 of 22) — the printed 7.4m–4.6m
rounding stands.

COMPETITIVE EDITORIAL UPGRADE (29 Nov): compact masthead (34px title, one
combined date line) plus a six-stat strip below it (verified numbers with
story + source labels; the 1,246 drones figure is labelled a Russia claim);
region + topic + source/status tags on the 3 leads and 3 tier-2 stories
(right-aligned on the kicker/title line); topic prefixes on the 10 grid
decks (deck font 14px, decks shortened a few words each, all measured to
fit 3 lines); DATE CHECK shortened. Regions follow sources.json's own
11-region scheme (Kunar = Central Asia, ship = Middle East / Gulf of Aden).
Six-section structure, 36 stories, 11 regions, timeline, map and El Niño
waves all preserved; no competitor artwork or layout copied (the make.fun
bounty page's text version exposes no ranked entry images to compare).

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
untouched. Entry.png 219,973 byte sha 3560cd3b, deterministic, main.py 2× to
/output/entry.png identical sha, remote HEAD bdf3b295 (entry b1582716), kit check 14 passed /
0 failed, thinking_reproduces 98.1%, 25 usage records, bundle sha 293748fd.

SURGICAL FIXES (29 Nov, user order — no design/layout/color/other-text
changes): Chess deck "Gukesh–Sindarov" → "Gukesh & Sindarov" so the name
breaks cleanly (the 120.5 px unbreakable token overflowed the 100.3 px
first line). NOTE: the literal change alone wraps to 4 lines and the
3-line limit would have cut the "(Chess.com)" source, so the period after
"2–2" was dropped to keep all facts + source on 3 lines (172.0 px).
Ship waves: arc x-range shifted from (i*48-10 … i*48+34) to (i*48 …
i*48+44) so all four arcs sit inside the 190 px frame (old first arc
started 10 px past the left border). Entry.png 219,939 byte sha 75eb47a9,
deterministic, main.py 2× to /output/entry.png identical sha, remote HEAD
9f8c1d70. NOT SUBMITTED — waiting for the user's word.

## Build

`render.py` (Pillow, build-time only) draws `entry.png` deterministically:

```sh
python3 render.py
```

## Run (grader entrypoint)

`main.py` is standard library only. It copies the committed `entry.png` to
the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
