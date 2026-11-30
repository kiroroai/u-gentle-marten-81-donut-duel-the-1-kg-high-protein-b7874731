"""Donut Duel entry: one complete donut recipe for 1 kg high-protein flour.

Writes the recipe to /output/entry.txt. Deterministic, stdlib only.
"""

import os

RECIPE = (
    "Donuts, 1 kg high-protein flour.\n"
    "1. Mix 1000 g flour, 11 g yeast, 110 g sugar and 15 g salt. "
    "Warm 430 ml milk to 40 C, whisk in 2 eggs and 2 tsp vanilla, pour in, knead 12 minutes; about 53% hydration. "
    "2. Add 100 g soft butter in pieces, knead 5 more minutes until windowpane-thin without tearing. "
    "Rest 30 minutes, covered. "
    "3. Proof 60 minutes at 26-28 C until doubled; finger-dent test: a dent that springs back slowly means ready. "
    "4. Divide into 24 pieces of about 80 g, roll to 1.5 cm, cut 8 cm rings with a 2 cm hole, proof 40 minutes at 26-28 C until puffy. "
    "5. Fry at 175 C, 90 seconds per side, flipping once, until deep golden; drain 5 minutes on a rack.\n"
    "Topping 1: vanilla glaze, 200 g icing sugar, 4 tbsp warm milk, 1 tsp vanilla.\n"
    "Topping 2: chocolate ganache, 150 g dark chocolate, 60 ml warm cream, stirred smooth.\n"
    "Tips: windowpane proves the strong flour is developed, a 30 minute rest stops spring-back when rolling, and oil below 170 C makes greasy donuts."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
