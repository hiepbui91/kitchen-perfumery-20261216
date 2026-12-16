"""Kitchen Perfumery: inspired-by Bleu de Chanel DIY perfume recipe.

Writes one short recipe (<=800 characters) to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os
from pathlib import Path

RECIPE = """Blue Hour, a kitchen perfume (100 g bottle)
Top: lemon 1.8 g, mint 0.7 g. Heart: grapefruit 1.5 g, ginger 1.0 g. Base: cedarwood 2.2 g, sandalwood 1.8 g, incense 1.0 g. The fragrance oils total 10.0 g; add 90.0 g perfumer's alcohol.
1) In a clean glass bottle on a 0.1 g kitchen scale, weigh the base oils first, then the heart, then the top. Swirl 30 seconds.
2) Pour in the alcohol, cap, and shake gently for 1 minute.
3) Macerate 2 weeks in a cool, dark cupboard, shaking once a day. Rest 2 more days, then decant into a spray bottle.
Patch test: dab one drop of the finished perfume on your inner elbow, wait 24 hours, and skip it if the skin itches or reddens. Keep away from eyes and flames, and don't spray skin that will sit in the sun."""


# Gram weights in the recipe, by pyramid layer: top 2.5 g, heart 2.5 g,
# base 5.0 g, so the woody base anchors the citrus-mint opening.
WEIGHTS_G = {
    "lemon": 1.8, "mint": 0.7,
    "grapefruit": 1.5, "ginger": 1.0,
    "cedarwood": 2.2, "sandalwood": 1.8, "incense": 1.0,
}
ALCOHOL_G = 90.0


def main() -> None:
    assert abs(sum(WEIGHTS_G.values()) - 10.0) < 1e-9
    assert abs(sum(WEIGHTS_G.values()) + ALCOHOL_G - 100.0) < 1e-9
    for note in WEIGHTS_G:
        assert note in RECIPE
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
