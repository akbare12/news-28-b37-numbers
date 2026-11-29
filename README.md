[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/akbare12/news-28-b37-numbers/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/akbare12/news-28-b37-numbers/reward.svg)](https://make.fun/bounty/news-image-20261128)

# The World in One Day — Saturday 28 November 2026

One image summing up the world's news of Saturday 28 November 2026, as a
newspaper front page: a giant serif date title, a six-number stat strip,
a region pill bar, a UTC timeline, three lead stories with WHY IT MATTERS,
eight more picture cards, 24 briefs, a numbered world map, and a DATE CHECK
box that names what was left out — and what had not happened yet.

35 stories in total (11 picture cards + 24 briefs) across 11 regions, every
one dated Saturday 28 November 2026 UTC, each with its source. All scenes
are drawn flat-vector illustrations, not photos.

## How it is built

- `gen.py` renders the 1024x1024 front page with Pillow at build time.
- `main.py` is standard-library only: it copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR` so the grader can run it anywhere.

## License

MIT — see LICENSE.
