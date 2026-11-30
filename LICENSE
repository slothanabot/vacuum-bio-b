#!/usr/bin/env python3
"""Choco-Peanut Protein Donuts -- make.fun "Donut Duel" entry (Account A).

Writes one complete donut recipe built on 1 kg of high-protein flour to
/output/entry.txt (overridable with OUTPUT_PATH for local testing).

Deterministic, no network, no secrets. The recipe text is rendered from
the ingredient table below, and the program self-verifies before writing:

* flour is exactly 1000 g (the competition is built on 1 kg of flour)
* dough weight and total protein are computed from the table, not typed in
* output is UTF-8 text of 1..1000 characters, not only whitespace
  (the sealed gate for /output/entry.txt)

Protein figures use standard values: high-protein flour 12%,
chocolate whey isolate 80%, Greek yogurt 10%, whole milk 3.4%,
eggs 13%, butter ~1%, instant yeast ~40%; sugar and salt 0%.
Dough hydration is ~58% (milk + yogurt + egg water vs flour),
yeast 1.1% and salt 1.8% of flour weight -- workable proportions
for a strong flour.
"""

import os
import sys

# (short label, grams, protein grams)
INGREDIENTS = [
    ("flour", 1000, 120),
    ("choc whey", 80, 64),
    ("Greek yogurt", 150, 15),
    ("sugar", 120, 0),
    ("milk", 380, 13),
    ("eggs (2 large)", 100, 13),
    ("butter", 80, 1),
    ("instant yeast", 11, 4),
    ("salt", 18, 0),
]

STEPS = (
    "1 Mix flour, whey, sugar, yeast, salt. Add yogurt, eggs, milk; knead 8 min.\n"
    "2 Knead in soft butter 5 min until smooth. Rest 10 min.\n"
    "3 Prove 60-75 min at 27\u00b0C until doubled.\n"
    "4 Roll 1.5 cm thick, cut 8 cm rings; prove 30-40 min until puffy.\n"
    "5 Fry 175\u00b0C, 60-75 sec a side, golden. Drain on a rack.\n"
    "6 Glaze while warm."
)

GLAZES = (
    "GLAZES: A) Choc-peanut: melt 100 g dark choc + 60 g peanut butter + "
    "30 g milk; dip, add chopped peanuts. "
    "B) Peanut-yogurt: stir 120 g yogurt + 60 g peanut butter + 40 g honey "
    "+ pinch salt; dip, drizzle melted choc."
)

TIPS = (
    "TIPS: 1) Keep oil at 175\u00b0C: cooler = greasy, hotter = burnt "
    "outside, raw inside. 2) Poke test: dents spring back slowly when "
    "ready to fry. 3) Cool 5 min before glazing; store airtight to stay soft."
)


def build_text() -> str:
    flour = next(g for label, g, _ in INGREDIENTS if label == "flour")
    assert flour == 1000, f"flour must be 1000 g, got {flour}"
    total_g = sum(g for _, g, _ in INGREDIENTS)
    total_protein = sum(p for _, _, p in INGREDIENTS)
    parts = []
    for label, grams, protein in INGREDIENTS:
        if protein:
            parts.append(f"{label} {grams} g ({protein})")
        else:
            parts.append(f"{label} {grams} g")
    dough = (
        f"DOUGH ({total_g} g, {total_protein} g protein): "
        + ", ".join(parts)
        + "."
    )
    return "\n\n".join(
        [
            "Choco-Peanut Protein Donuts (1 kg high-protein flour, ~24)",
            dough,
            STEPS,
            GLAZES,
            TIPS,
        ]
    )


def main() -> int:
    text = build_text()
    total_g = sum(g for _, g, _ in INGREDIENTS)
    total_protein = sum(p for _, _, p in INGREDIENTS)
    # Gate self-checks (mirror the sealed scorer): UTF-8, 1..1000 chars.
    encoded = text.encode("utf-8")
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1..1000"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {out_path}: {len(text)} chars, {len(encoded)} bytes")
    print(f"dough: {total_g} g total, {total_protein} g protein (flour 1000 g)")
    print("gate check: OK (1..1000 chars, non-blank UTF-8)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
