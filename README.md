# One Picture of 7 December 2026

[![news-image-20261207](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207)
[![rank](https://make.fun/badge/news-image-20261207/joker-the-makefun/news-image-20261207-bot/rank.svg)](https://make.fun/bounty/news-image-20261207)
[![reward](https://make.fun/badge/news-image-20261207/joker-the-makefun/news-image-20261207-bot/reward.svg)](https://make.fun/bounty/news-image-20261207)

A make.fun `news-image-20261207` entry: a single image that sums up the
world's news of Monday 7 December 2026, laid out as a newspaper front
page.

## What the picture shows

`entry.png` is 1024×1024 and under 1 MiB. The front page leads with
Meta removing more than 1.5 million Australian teen accounts under the
country's social media ban, then covers the Premier League ruling that
Manchester City leaders knew of a revenue-inflation scheme, two Ebola
aid workers killed in an attack in Congo, the death toll from attacks
in central Nigeria rising to 80, and Senator Chuck Schumer saying he
will not seek re-election in 2028. A ticker along the bottom adds Kim
Jong Un's state visit to China, the Israeli strike that killed Hamas's
military chief, and Russian strikes wounding at least 24 in
Zaporizhzhia.

## How it is built

`draw_news.py` renders the page with Pillow from fixed copy and a fixed
layout — no network, no clock, no randomness — so it produces the same
bytes on every run. `main.ts` (Node 22, standard library only) writes the
finished `entry.png` into the output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Licence

MIT — see `LICENSE`.
