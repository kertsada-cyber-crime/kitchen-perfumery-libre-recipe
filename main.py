"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes a short, beginner-friendly DIY perfume recipe inspired by YSL
Libre's public notes to /output/entry.txt. Stdlib only.
"""

import os

ENTRY = """Libre at Home — a beginner's inspired-by blend for one 10 g bottle.

Top: lavender oil 0.30 g, mandarin oil 0.15 g, blackcurrant accord 0.08 g, petitgrain oil 0.07 g.
Heart: lavender oil 0.20 g, orange blossom absolute 0.45 g, jasmine absolute 0.25 g.
Base: vanilla extract 0.20 g, musk accord 0.12 g, cedarwood oil 0.10 g, ambergris accord 0.08 g.
Carrier: perfumer's alcohol 8.00 g.

Mix: weigh the oils base-first into a small glass bottle, add the alcohol, cap and swirl gently. Rest (macerate) 2 weeks in a cool, dark cupboard, shaking every few days. Chill 1 day, filter through a coffee filter, then bottle.

Patch test: dab one drop on your inner arm and wait 24 hours before wearing it.
"""


def main() -> None:
    # Gate check from the bounty rules: 1-800 UTF-8 characters, not blank.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, must be 1-800"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
