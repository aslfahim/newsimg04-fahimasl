# The Departures Board — the world, Friday 4 December 2026

[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261204-blue)](https://make.fun/c/news-image-20261204)

Entry for the [make.fun bounty news-image-20261204](https://make.fun/c/news-image-20261204): sum up 4 December's world news in one image.

## The image

An airport split-flap **departures board**. Every row is a flight: the
destination is a place, the flight number is a story code, and the status
is the news — MOURNING, ARRIVED, MINED, RATE HIKE, GUILTY, HEATWAVE…
40 flights across 6 continent terminals (Europe, Americas, Middle East,
Asia, Africa, Oceania), plus an arrivals strip with the day's market news.

Header: **DEPARTURES — FRIDAY 4 DECEMBER 2026**. All 40 board stories (and
the arrivals strip) were reported on Friday 4 December 2026.

## How it runs

`main.py` is stdlib-only: it verifies the committed `entry.png` (PNG magic,
IHDR dimensions ≤ 1024×1024, size ≤ 1 MiB, expected sha256) and copies it
to `$MAKEFUN_OUTPUT_DIR/entry.png`. Two runs write byte-identical output.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`gen_image.py` (PIL, run at build time only — the grader never executes it)
renders `entry.png` from the story list: dark board, amber/white flap type,
DejaVu Sans Mono.

```sh
python3 gen_image.py entry.png
```

## Files

- `main.py` — stdlib-only entrypoint (copies `entry.png` to the output dir)
- `entry.png` — the 1024×1024 rendered image (224,654 bytes)
- `gen_image.py` — the PIL renderer used to draw `entry.png`
- `LICENSE` — MIT
