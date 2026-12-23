"""Santal 33 at the Kitchen Table: a beginner's inspired-by recipe.

Revision: the formula is now built from a structured ingredient table,
the gram total is checked in code, and the method is written as three
numbered kitchen steps instead of one paragraph.
"""

import os

# (ingredient, grams) -- a 20% concentrate in perfumer's alcohol.
# Iso E Super and Ambroxan form the dry, woody frame; Australian
# sandalwood plus Sandalore carry the sandalwood note, methyl ionone
# gamma the iris, Suederal the leather, cypriol the papyrus.
FORMULA = [
    ("perfumer's alcohol", 80.00),
    ("Iso E Super", 7.00),
    ("Australian sandalwood oil", 4.40),
    ("Sandalore (sandalwood)", 1.80),
    ("Ambroxan (ambrox)", 1.80),
    ("methyl ionone gamma (iris)", 1.40),
    ("Virginia cedarwood (cedar)", 1.20),
    ("cypriol (papyrus)", 1.00),
    ("cardamom oil", 0.90),
    ("Suederal (leather)", 0.40),
    ("violet leaf absolute (violet)", 0.10),
]

TITLE = "Santal 33 at the Kitchen Table (inspired-by, not Le Labo's formula)"

METHOD = [
    "1. Weigh everything into a clean glass bottle, alcohol last; "
    "swirl gently until clear.",
    "2. Cap, label with the date, and macerate 4 weeks in a dark "
    "cupboard, swirling once a week; then rest 1 more week to cure.",
    "3. Decant into a spray bottle. Patch-test one spray on your "
    "inner elbow and wait 24 hours; stop if it itches or reddens.",
]

CLOSING = (
    "Expect dry sandalwood and iris over soft leather, papyrus and "
    "cedar, with cardamom's green sparkle and a whisper of violet."
)


def render():
    total = sum(grams for _name, grams in FORMULA)
    assert abs(total - 100.00) < 1e-9, total
    lines = [TITLE, "", "Makes 100.00 g of eau de parfum:"]
    lines += [f"- {name}: {grams:.2f} g" for name, grams in FORMULA]
    lines += ["", *METHOD, "", CLOSING]
    return "\n".join(lines) + "\n"


def main():
    text = render()
    assert len(text) <= 1000, len(text)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(path, 0o644)
    print(text, end="")


if __name__ == "__main__":
    main()
