# news-image-20261127
[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/745906790xf-cpu/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/745906790xf-cpu/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

## About this entry

This entry is a single-page newspaper front page for Friday, 27 November 2026,
rendered as a 1024x1024 PNG. The lead story reports Donald Trump proposing a
25% tariff on Indian goods after two Section 301 investigations. A "day in
numbers" strip pulls out the figures that define the day: the 25% tariff, 31
people killed near Cairo, Elon Musk's roughly $18bn SpaceX share pledge, 213
people missing in floods in Nepal, and 12,000 confirmed Ebola cases in DR
Congo.

Six news cards cover the Macy's Thanksgiving parade being postponed for the
first time in 100 years as storms swept the US, the fuel tanker crash and fire
near Cairo, the blast and fire at Bangkok's Bangchak oil refinery, Nvidia
halting server shipments to four Southeast Asian countries, Musk's pledge of
two SpaceX shares to every child in America, and a Pakistani astronaut
becoming the first foreigner to fly on a Chinese space mission aboard
Shenzhou-24. An "Also on Friday" list rounds up eight more stories, from US
tariff rises on China, the EU and Brazil to EU leaders weighing a €1.6 trillion
budget and further Ukraine aid.

## Running it

Copy the poster to an output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Regenerate the poster image itself (requires Pillow):

```sh
python3 render_poster.py
```
