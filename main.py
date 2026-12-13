#!/usr/bin/env python3
"""Write a short beginner DIY perfume recipe inspired by Coco Mademoiselle."""

import os
from pathlib import Path

RECIPE = """Two-Spray Coco - 10ml afternoon copycat
Twist: layer two tiny sprays on skin so citrus stays bright over florals.
Need: two 5ml sprays, perfumer's alcohol or vodka, distilled water, oils below.
A (top): 6 drops Sicilian orange, 5 bergamot, 4 lychee.
B (heart/base): 5 drops May rose, 5 jasmine, 3 lychee, 4 patchouli, 2 vetiver, 3 vanilla, 4 white musk.
1. Put drops A in bottle 1, fill with alcohol, shake.
2. Put drops B in bottle 2, fill with alcohol, shake.
3. Add 5 drops distilled water to each; shake again.
4. Rest in a dark cupboard overnight (4 hours minimum), shake before use.
5. Spray A on your wrist, wait 30 seconds, spray B over it.
Patch-test your inner arm first; stop if it stings or reddens. Keep from eyes and flames. Inspired-by, not the original.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
