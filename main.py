"""Donut Duel entry writer.

Writes the v3 high-protein donut recipe to /output/entry.txt.
Stdlib only, deterministic, no trailing newline.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Donuts, 1 kg high-protein flour.\n"
    "1. Mix 1000 g flour, 11 g yeast, 110 g sugar and 15 g salt. "
    "Warm 500 ml milk to 40 C, whisk in 2 eggs, about 100 g, and 2 tsp vanilla, "
    "pour in, knead 12 minutes; ~60% hydration (milk + eggs). "
    "2. Add 100 g soft butter in pieces, knead 5 more minutes until windowpane-thin. "
    "Rest 30 minutes, covered. "
    "3. Proof 60 minutes at 26-28 C until doubled; finger-dent test: "
    "a dent that springs back slowly means ready. "
    "4. Divide into 24 pieces of about 75 g, roll to 1.5 cm, cut 8 cm rings, "
    "2 cm hole, proof 40 minutes at 26-28 C until puffy. "
    "5. Fry at 175 C, 90 seconds per side, flipping once, until deep golden "
    "and smelling of vanilla; drain 5 minutes.\n"
    "Topping 1: vanilla glaze, 200 g icing sugar, 4 tbsp warm milk, 1 tsp vanilla.\n"
    "Topping 2: chocolate ganache, 150 g dark chocolate, 60 ml warm cream, stirred smooth.\n"
    "Tips: windowpane proves the strong flour is developed, "
    "a 30 minute rest stops spring-back when rolling, "
    "and oil below 170 C makes greasy donuts."
)


OUTPUT_PATH = Path("/output/entry.txt")
EXPECTED_CHARS = 985


def main() -> None:
    assert len(ENTRY_TEXT) == EXPECTED_CHARS, len(ENTRY_TEXT)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
