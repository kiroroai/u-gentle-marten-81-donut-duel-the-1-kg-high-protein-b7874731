"""Donut Duel entry: one complete donut recipe for 1 kg high-protein flour.

Writes the recipe to /output/entry.txt. Deterministic, stdlib only.
"""

import os

RECIPE = (
    "Tender donuts, 1 kg high-protein flour.\n"
    "Mix 1000 g high-protein flour, 11 g instant yeast, 110 g sugar and 15 g salt. "
    "Warm 470 ml milk to 40 C, whisk in 3 eggs and 2 tsp vanilla. "
    "Pour into the flour and knead 12 minutes. "
    "Add 100 g soft butter in pieces, knead 5 more minutes until a stretched piece turns thin without tearing. "
    "Rest 30 minutes, covered. Proof 60 minutes in a warm spot until doubled. "
    "Roll to 1.5 cm, cut 8 cm rings with a 2 cm hole using a floured cutter, proof 40 minutes until puffy. "
    "Fry at 175 C, 2 minutes per side, flipping once, until deep golden. Drain on a wire rack for 5 minutes.\n"
    "Topping 1: vanilla glaze, 200 g icing sugar, 4 tbsp warm milk, 1 tsp vanilla.\n"
    "Topping 2: cinnamon sugar, 120 g sugar with 2 tsp cinnamon, tossed while warm.\n"
    "Tips: the windowpane test proves the strong flour is developed, a 30 minute rest stops the dough springing back when rolled, and oil cooler than 170 C makes greasy donuts."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
