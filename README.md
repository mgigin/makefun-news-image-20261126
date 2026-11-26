# The World in One Day — Thursday 26 November 2026

Entry for the make.fun bounty **news-image-20261126** ("Sum up 26 November's
world news in one image").

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/mgigin/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/mgigin/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

## What it is

One front page that sums up Thursday 26 November 2026: 31 stories across
6 regions, each one happened or was first reported on that Thursday
(verified against sources dated 26 November 2026, and cross-checked so
nothing repeats from the 21–25 November entries). The layout is a newspaper
front page with a stat band of big numbers (14 tariff partners, a €45bn EU
loan, 5 jets damaged, 60 mph gusts, a €22bn spending spree, 48 hours),
three hero leads with large original scene illustrations (US tariffs on 14
trading partners, Kim Jong Un ordering tactical nuclear weapons spread
wider, and the nor'easter that stole Thanksgiving Day), ten mid cards each
with its own motif, a world map with numbered pins, a BY THE CLOCK (UTC)
timeline strip, 18 more stories, and a DATE CHECK box listing nearby
events that belong to other days and are deliberately excluded — the Cairo
tanker fire, the Shenzhou-24 docking, the Miss Universe crowning, the
Houthis' Ras Tanura claim, the Hormuz tanker mines, the SpaceX 'Starmind'
clearance, the Netanyahu bribery hearing, the Macy's postponement decision,
the Canary Islands arrivals record and the Bogor mine flood are shown only
there, never as Thursday news.

## How it runs

- `entry.png` — the rendered front page, 1024×1024, drawn in code by
  `make_image.py` (Python + Pillow, deterministic: byte-identical across
  runs).
- `main.ts` — the entry program. It validates the shipped PNG (signature,
  IHDR size, 1 MiB cap, IEND tail) and copies it byte for byte to
  `$MAKEFUN_OUTPUT_DIR` or `/output/entry.png`, then reads the copy back
  to prove the bytes match.

Regenerate the image:

```
python3 make_image.py
```

Run it locally:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=c6yw2yzb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
