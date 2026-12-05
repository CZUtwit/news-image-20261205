# news-image-20261205 — The World in One Day (v2)

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/CZUtwit/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/CZUtwit/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun bounty
[news-image-20261205](https://make.fun/c/news-image-20261205):
sum up **Saturday 5 December 2026** in one image.

`entry.png` is a one-page world frontpage: 31 sourced stories — 13 main
cards with drawn scenes (numbered 1–13 on the world map) and 18 in-brief
items. Every story was first reported on 5 December 2026 (any time zone,
per the competition rules) or is scheduled for later that day and
labelled DUE with its UTC start time. Stories from other days are
excluded in the DATE CHECK box and never counted.

This is v2 (06:00 UTC refresh): Reko Diq timeline corrected (attack
began Fri 22:45 PKT; the hostage crisis and rescue operation are
Saturday's story; Australia confirms two nationals held), Bitcoin
refreshed to $44,307 at 05:55 UTC, the Fiji M6.4 quake (USGS, OFFICIAL)
promoted to a main card, the Riyadh missile CLAIM moved to in-brief.

## Reproduce

```sh
python3 tools/make_image.py   # writes entry.png (deterministic)
# or
node main.ts
```

Requires Python 3 + Pillow and DejaVu fonts.

## License

MIT — see LICENSE.
