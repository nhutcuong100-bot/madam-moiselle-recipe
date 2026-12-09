#!/usr/bin/env python3
"""Write one short DIY perfume recipe to /output/entry.txt.

The recipe is an original 'inspired by' recreation of the Madam Moiselle
scent from its public notes: citrus top, floral heart, warm musky base.
It gives ingredients with drop proportions, maceration steps and a safety
note, and fits the competition gate of 1-280 characters.
"""

import os

RECIPE = (
    "In 30ml alcohol: 3 orange, 2 mandarin, 2 bergamot, 1 orange blossom; "
    "heart 3 Turkish rose, 2 jasmine, 1 ylang ylang, 1 mimosa; "
    "base 2 patchouli, 1 white musk, 2 vanilla, 1 vetiver, 1 tonka, "
    "1 opoponax drops. Macerate 4 wks, shake weekly, filter. "
    "Patch-test; avoid eyes, flames."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
