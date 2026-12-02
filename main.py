"""One Pound, One Perfect Banana Cake.

Writes the complete classic banana cake recipe to /output/entry.txt.
Stdlib only, no network, no side effects beyond the entry file.
The recipe uses 1 lb (454 g) each of flour, butter, sugar, eggs and
very ripe bananas, with mixing and baking steps, two variations and
three fail-proof tips, all inside the 1000-character cap.
"""

import os

ENTRY = """One Pound Banana Cake
1 lb (454g) flour, 1 lb (454g) butter, 1 lb (454g) sugar, 8-9 large eggs (1 lb/454g shelled), 1 lb (454g) very ripe bananas, mashed. Heat oven to 175C (350F). Grease and line a 23cm round tin. Cream butter and sugar 4 min until pale and fluffy. Beat in eggs one at a time, then stir in bananas. Fold in flour in two parts until just combined. Spoon into tin, smooth the top. Bake 55-60 min until golden and a skewer comes out clean. Cool 15 min in tin, then on a rack. Moist, buttery golden crumb with a deep banana aroma and crisp edges.
Variations: (1) Chocolate chip: fold in 100g dark chocolate chips. (2) Spiced walnut: add 1 tsp cinnamon and 80g chopped walnuts.
Tips: (1) Use black-spotted bananas for moisture and flavour - underripe fruit bakes dry and bland. (2) Do not overmix after the flour: stop when streaks vanish or the crumb turns tough. (3) Check at 50 min; if browning fast, tent loosely with foil so it rises evenly and stays moist."""


def gate_check(text):
    """Entry must be UTF-8 text of 1 to 1000 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1-1000 characters, got %d" % len(text))
    text.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8-encodable text
    return True


def main():
    gate_check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()
