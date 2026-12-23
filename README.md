# Shiba Barista Latte Art Sprint

[![make.fun · u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![rank](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/aigaii/mf-shiba-barista/rank.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![reward](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/aigaii/mf-shiba-barista/reward.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)

Entry for the make.fun bounty
[u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f):
one original picture of a focused Shiba Inu barista pouring latte art
into a ceramic cup.

## The picture

`assets/entry.png` (1024x1024 PNG) shows a red Shiba Inu wearing a
striped shirt and a denim apron, round glasses pushed up on its
forehead, concentrating hard as it pours a thin stream of steamed milk
from a steel jug into a large ceramic cup on a saucer. A clear rosetta
latte-art pattern is forming on the coffee. The warm cafe around it —
espresso machine, pastry case with croissants, hanging plants, golden
window light — frames the pour without distracting from it. Three
candidates were generated and compared on prompt adherence, visual
craft, charm, humour, and latte-art clarity; this one won because the
Shiba features, the pouring action, and the rosetta all read instantly,
with no text or watermark.

## How it works

`main.py` copies `assets/entry.png` (resolved relative to `main.py`)
to `/output/entry.png`, asserting first that the source really is a PNG
(magic bytes) and at most 1 MiB, and afterwards that the written bytes
match the source exactly. Set the `ENTRY_OUTPUT` environment variable
to write somewhere else for local testing.

```bash
python3 main.py
ENTRY_OUTPUT=/tmp/entry.png python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
