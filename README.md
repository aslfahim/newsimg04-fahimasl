# newsimg04-fahimasl

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/aslfahim/newsimg04-fahimasl/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/aslfahim/newsimg04-fahimasl/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

The Departures Board — the world, Friday 4 December 2026. An airport split-flap departures board: 40 flights (stories) across 6 continent terminals, all reported Friday 4 December 2026, plus an arrivals strip with the day's market news.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` is stdlib-only: it verifies the committed `entry.png` (PNG magic, IHDR dimensions ≤ 1024×1024, size ≤ 1 MiB, expected sha256) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`. Two runs write byte-identical output.

`gen_image.py` (PIL, run at build time only — the grader never executes it) renders `entry.png` from the story list: dark board, amber/white flap type, DejaVu Sans Mono.

```sh
python3 gen_image.py entry.png
```

## Files

- `main.py` — stdlib-only entrypoint (copies `entry.png` to the output dir)
- `entry.png` — the 1024×1024 rendered image (224,654 bytes)
- `gen_image.py` — the PIL renderer used to draw `entry.png`
- `LICENSE` — MIT

---

<sub>Entered on [make.fun](https://make.fun/?ref=133qnwc2&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
