#!/usr/bin/env python3
"""Write one beginner perfume recipe inspired by Santal 33's published notes.

The program writes /output/entry.txt: a 100 gram spray recipe with exact
grams, simple mixing and maceration steps, a curing time, and a patch-test
warning. It is an original kitchen-table blend, not Le Labo's formula.
"""

import os

# Grams for one 100.00 g batch of eau de parfum (20% fragrance, 80% alcohol).
# Sandalwood leads (oil plus Sandalore), methyl ionone gives the powdery iris,
# Suederal gives soft leather, and cypriol gives the dry papyrus note.
INGREDIENTS = [
    ("perfumer's alcohol", 80.00),
    ("Iso E Super", 7.00),
    ("Australian sandalwood oil", 4.40),
    ("Sandalore (sandalwood molecule)", 1.80),
    ("Ambroxan (ambrox)", 1.80),
    ("methyl ionone gamma (powdery iris)", 1.40),
    ("Virginia cedarwood oil", 1.20),
    ("cypriol oil (papyrus)", 1.00),
    ("cardamom oil", 0.90),
    ("Suederal leather accord", 0.40),
    ("violet leaf absolute", 0.10),
]


def recipe_text():
    total = round(sum(grams for _, grams in INGREDIENTS), 2)
    assert total == 100.00, total
    weighed = "; ".join(f"{name} {grams:.2f} g" for name, grams in INGREDIENTS)
    lines = [
        "SANTAL AT THE KITCHEN TABLE - 100 g spray",
        "Inspired by Santal 33's notes, not Le Labo's formula: dry "
        "sandalwood and iris over soft leather, lifted by cardamom.",
        f"Weigh (0.01 g scale): {weighed}. Total 100.00 g.",
        "1) Ambroxan plus alcohol in a clean amber bottle; stand in warm "
        "(not hot) water, swirl until dissolved.",
        "2) Add the rest, cap, shake one minute.",
        "3) Macerate 4 weeks in a dark cupboard: shake daily in week 1, "
        "then weekly.",
        "4) Cure 1 more week undisturbed, then decant to a spray bottle; "
        "coffee-filter only if cloudy.",
        "Patch test first: spray inner elbow, wait 24 hours; do not use "
        "if it burns, itches, or reddens. Keep from eyes, broken skin, "
        "and flames; never ingest.",
    ]
    return "\n".join(lines) + "\n"


def main():
    os.umask(0o022)
    text = recipe_text()
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
