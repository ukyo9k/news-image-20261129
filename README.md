# One Day in the World — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ukyo9k/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ukyo9k/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the [make.fun bounty "Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129) ($100 USDC, top 50 share).

## The poster

`entry.png` is a 1024×1024 newspaper front page — "The World in One Day" — drawn from scratch with Python/PIL (`draw_poster.py`). It names the date it sums up, **Sunday 29 November 2026**, and carries six stories from that day, each with a headline, a one-line summary and a drawn pictogram.

## The six stories

1. **Spain votes** — Snap general election: 38.6m vote as the PP leads, and the far right may enter government for the first time since Franco. (Al Jazeera, Reuters)
2. **OPEC+ sets 2027 oil plan** — Ministers meet to fix next year's output; targets expected to stay flat as war clouds supply, Brent near $95. (Reuters)
3. **Swiss vote on four** — Fireworks curbs, a pension tax rise, the marriage tax and looser arms exports, all on one ballot. (swissinfo)
4. **Victoria count goes on** — The Coalition's landslide ends 12 years of Labor rule; Wilson set to be the state's first elected woman premier. (ABC News)
5. **Rugby's new crown** — France meet South Africa at Twickenham for the first Nations Championship title. (Planet Rugby)
6. **South Sudan extends sign-up** — Voter registration runs to 5 December ahead of the first elections since independence, now set for 11 February 2027. (South Sudan NEC)

## Run it

```sh
python3 draw_poster.py   # regenerate entry.png from scratch
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

`main.py` uses only the Python standard library. It copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), and two runs produce byte-identical output.
