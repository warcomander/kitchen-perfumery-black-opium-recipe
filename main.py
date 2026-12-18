"""Kitchen perfumery entry: a 30 g coffee-vanilla EDP recipe.

The program renders one short recipe text from the gram table below
and writes it to /output/entry.txt for the grader.  Every weight is a
multiple of 0.10 g so a basic 0.1 g kitchen scale can measure it, and
the concentrate is 15 percent of the finished 30.00 g batch.
"""

import os

# Fragrance oils in weighing order, grams each.  The eight public
# notes are vanilla, coffee, jasmine, orange blossom, pear,
# patchouli, cedarwood and pink pepper -- nothing else is added.
OILS = [
    ("vanilla fragrance oil", 1.10),
    ("coffee fragrance oil", 0.90),
    ("jasmine oil", 0.70),
    ("orange blossom oil", 0.40),
    ("pear fragrance oil", 0.40),
    ("patchouli essential oil", 0.40),
    ("cedarwood essential oil", 0.40),
    ("pink pepper essential oil", 0.20),
]

ALCOHOL_GRAMS = 25.50
BATCH_GRAMS = 30.00


def oil_total():
    """Sum of the fragrance oils, rounded to scale precision."""
    return round(sum(grams for _name, grams in OILS), 2)


def weigh_line():
    """The single weighing instruction, oils first, alcohol last."""
    parts = [f"{name} {grams:.2f} g" for name, grams in OILS]
    parts.append(f"perfumer's alcohol, 96% ethanol, {ALCOHOL_GRAMS:.2f} g")
    joined = "; ".join(parts)
    return (
        f"Weigh (0.1 g kitchen scale): {joined}. "
        f"Oils {oil_total():.2f} g + alcohol {ALCOHOL_GRAMS:.2f} g "
        f"= {BATCH_GRAMS:.2f} g."
    )


def recipe_text():
    """Assemble the full recipe exactly as the judge will read it."""
    lines = [
        "Coffee-Vanilla EDP inspired by Black Opium's public notes. "
        "Makes 30.00 g (~35 ml), 15% concentrate.",
        weigh_line(),
        "1. Add oils to a clean glass bottle: vanilla, patchouli, cedar "
        "first; jasmine, orange blossom next; pear, pink pepper, coffee "
        "last. Swirl 1 minute; rest capped 48 hours.",
        "2. Add alcohol (never vodka/rubbing alcohol), swirl gently, cap, "
        "label date + formula.",
        "3. Macerate 3-4 weeks, cool and dark, swirling weekly. If cloudy, "
        "chill 24 hours and coffee-filter into a spray bottle.",
        "Safety: flammable; ventilate; avoid eyes, broken skin, children; "
        "obey supplier IFRA skin limits. Patch-test 1 spray on inner "
        "forearm, wait 24 hours; stop if redness/itching.",
    ]
    return "\n".join(lines)


def main():
    # Render once, sanity-check the batch arithmetic and the
    # 1000-character gate, then write the entry with no trailing
    # newline so the character count stays exact.
    text = recipe_text()
    assert abs(oil_total() + ALCOHOL_GRAMS - BATCH_GRAMS) < 1e-9
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
