"""Rain on a White Shirt — a Coco Mademoiselle-inspired DIY perfume recipe.

Writes the recipe text to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output). Deterministic: same bytes on every run.
"""

import os

RECIPE = (
    "Rain on a White Shirt — Coco Mademoiselle-inspired 15 ml spray, "
    "~20% oils, 60 drops total. Use craft-shop fragrance/essential oils. "
    "Base first: patchouli 10, white musk 8, vanilla 6, vetiver 4 "
    "(musk+vanilla soften patchouli to clean warm skin, not earth). "
    "Heart: May rose 10, jasmine 6, lychee 4 (more lychee turns candy). "
    "Top: Sicilian orange 7, bergamot FCF 5. "
    "1) Put base in a small glass, swirl 30 seconds. "
    "2) Add heart, swirl, rest 10 minutes. "
    "3) Add top + 12 ml perfumer's alcohol, funnel into a dark spray "
    "bottle, shake 20 seconds. "
    "4) Rest 1 hour, shake, test on a coffee filter: orange sparkle, "
    "rose-lychee glow, then patchouli-musk like a clean shirt after rain. "
    "Safety: FCF bergamot only, patch-test first, keep from flame. "
    "Inspired-by, not Chanel's formula."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
