"""Midnight Honey-Butter Toast.

Writes one short toast recipe to /output/entry.txt.
Pure Python standard library only. Deterministic: the same
bytes on every run.
"""

import os

RECIPE = """Midnight Honey-Butter Toast

Take one slice of thick white bread and spread it edge to edge
with 1 tablespoon of softened salted butter. Toast it in a dry
pan over medium heat until both sides are deep gold and the
edges crackle.

While it is still hot, drizzle 1 tablespoon of honey over the
top and watch it melt into the crumb. Dust with 1/2 teaspoon
of cinnamon, then finish with a pinch of flaky sea salt.

The salt makes the honey taste wilder, the cinnamon warms the
slice, and the butter keeps every bite soft inside and crisp
outside. Eat it warm, standing in the kitchen.
"""

BREAD_SLICES = 1
INGREDIENTS = ["salted butter", "honey", "cinnamon", "flaky sea salt"]


def validate(text):
    """Check the recipe against the competition gates."""
    chars = len(text)
    assert 1 <= chars <= 600, f"char count {chars} outside 1-600"
    assert BREAD_SLICES == 1, "must use exactly one slice of bread"
    assert len(INGREDIENTS) <= 4, f"{len(INGREDIENTS)} ingredients, max 4"
    assert text.strip(), "entry must not be only whitespace"
    return chars


def main():
    chars = validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({chars} chars, "
          f"{len(INGREDIENTS)} ingredients, {BREAD_SLICES} slice of bread)")


if __name__ == "__main__":
    main()
