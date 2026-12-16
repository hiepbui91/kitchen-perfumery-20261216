# Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe

[![make.fun](https://img.shields.io/badge/make.fun-u--anhtan7d123--kitchen--perfumery--inspired--by--bleu--de--d79be29d-blue)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![repo](https://img.shields.io/badge/GitHub-hiepbui91%2Fkitchen--perfumery--20261216-black)](https://github.com/hiepbui91/kitchen-perfumery-20261216)

Entry for the make.fun bounty
[u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d).

## The recipe

"Blue Hour" — a 100 g kitchen perfume built as a balanced pyramid from the
public notes: lemon and mint on top (2.5 g), grapefruit and ginger in the
heart (2.5 g), and cedarwood, sandalwood and incense anchoring the base
(5.0 g), for 10.0 g of fragrance oils in 90.0 g of perfumer's alcohol.
Every weight is measurable on a 0.1 g kitchen scale, the mixing order runs
base → heart → top, maceration is two weeks in a cool dark cupboard with a
daily shake, and it ends with a specific 24-hour inner-elbow patch test
plus sun/eye/flame cautions.

## Run

```sh
python3 main.py
# writes the recipe to /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/kitchen-out python3 main.py
cat /tmp/kitchen-out/entry.txt
```

The program writes one text (744 characters, within the 1–800 limit) to
`entry.txt` in the output directory, honoring `MAKEFUN_OUTPUT_DIR` when
set and defaulting to `/output`.

Bounty: https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d
