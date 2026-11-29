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
