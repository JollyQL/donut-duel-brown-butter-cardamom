"""Write the donut recipe to /output/entry.txt.

Gate: UTF-8 text of 1 to 1000 characters. Complete recipe with
exact amounts, times, temperatures, and a glaze.
"""

import os

RECIPE = """Brown-Butter Cardamom Donuts, 12
Dough: 500g bread flour, 240ml milk (40C), 7g instant yeast, 50g sugar, 2 eggs, 60g soft butter, 8g salt, 1 tsp cardamom, zest of 1 orange, 1 tsp vanilla.
1. Whisk milk, yeast, 1 tsp sugar; rest 5 min until foamy.
2. Mix flour, rest of sugar, salt, cardamom, zest. Add yeast milk, eggs, vanilla; knead 5 min. Add butter in 3 pieces; knead 5-7 min until smooth, elastic, tacky.
3. Cover; proof 60-75 min at 24-26C until doubled.
4. Roll 12mm thick on floured board. Cut 8cm rounds, 3cm holes; reroll scraps once. On floured parchment, cover, proof 30-40 min until puffy; fingertip dent springs back slowly.
5. Heat 1.5L neutral oil to 175C. Fry 3 at a time 60-75 sec/side, deep golden; drain on rack 2 min. Hold oil 170-180C between batches.
Glaze: brown 60g butter 3-4 min, amber and nutty; whisk in 180g sifted powdered sugar, 45ml milk, 15ml orange juice, 1/2 tsp vanilla, pinch salt, until pourable.
6. Dip warm tops, drip 10 sec, set 10 min. Eat same day."""


def main():
    assert 1 <= len(RECIPE) <= 1000 and RECIPE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
