# The World in One Day — news-image-20261128

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/agusg28/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/agusg28/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

A flat-vector newspaper front page summing up **Saturday 28 November 2026**
in one 1024×1024 PNG: **12 verified stories · 6 continents**.

- Giant date header + 5 key figures (1,246 drones claimed · 10 Kunar dead ·
  62% Taiwan yes · 34 Ecuador dead · 100th Macy's parade).
- 6 main cards (Gulf intercepts, Ukraine drone war, Taiwan + Victoria
  elections, El Niño floods, Kunar school blast, Macy's 100th parade),
  each with a category badge and an epistemic badge (CONFIRMED / CLAIM).
- WORLD WIRE: 6 more stories (Sudan, Albania, Myanmar, Kamchatka, Space,
  Chess). Every story happened or was first reported on Sat 28 Nov 2026,
  except two items explicitly labelled (26 Nov) for context (the Pacific
  Archer ship incident and the Sudan IOM figures). See `sources.json` for
  the story → outlet → date record.
- Footer: world map with numbered pins, a UTC timeline strip, a DATE CHECK
  panel, and a sources line listing only outlets actually used.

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
