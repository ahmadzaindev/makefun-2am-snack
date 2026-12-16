"""The 2 AM three-ingredient snack recipe.

Brief order: (1) a real recipe with exactly three
ingredients and a few quick steps, (2) genuinely craveable,
(3) ingredients plausibly at home at night, little cleanup,
(4) plain enough for a half-awake cook, (5) memorable without
fuss. Gate: 1-600 characters.
"""

import os

LIMIT = 600

CANDIDATES = [
    "2 AM Crispy Rice Egg. Ingredients (3): 1 cup leftover "
    "cooked rice, 1 egg, 1 tsp soy sauce. Steps: 1) Press "
    "the fridge-cold rice flat in a hot nonstick pan, leave "
    "it 3 "
    "minutes, until the edges turn crisp and golden. "
    "2) Crack the egg over it and scramble it through the "
    "rice for 1 minute. 3) Splash on the soy sauce, toss "
    "once, and eat straight from the pan. Salty, crispy, "
    "soft in the middle -- one pan, no plate, done in 5 "
    "minutes.",
    "Midnight Cheese Tortilla. Ingredients (3): 1 flour "
    "tortilla, a handful of shredded cheese, 2 spoonfuls of "
    "salsa. Steps: 1) Cheese and salsa on half the "
    "tortilla, fold it shut. 2) Toast in a dry pan 2 "
    "minutes a side until crisp and melted. 3) Eat over "
    "the sink like a person with a plan.",
    "Peanut Butter Banana Toast. Ingredients (3): 1 slice "
    "of bread, peanut butter, half a banana. Steps: "
    "1) Toast the bread dark. 2) Spread peanut butter "
    "thick while it is hot so it melts. 3) Lay banana "
    "coins on top and eat immediately.",
    "Microwave Mug Brownie. Ingredients (3): 4 spoonfuls "
    "of chocolate spread, 1 egg, 2 spoonfuls of flour. "
    "Steps: 1) Stir everything in a mug. 2) Microwave 60 "
    "seconds. 3) Eat warm with the same spoon.",
    "Buttered Cinnamon Toast. Ingredients (3): bread, "
    "butter, cinnamon sugar. Steps: 1) Toast the bread. "
    "2) Butter it edge to edge. 3) Shake cinnamon sugar "
    "over and eat standing up.",
]

# Night-fridge staples a half-awake person actually has (3).
STAPLES = ("leftover", "egg", "rice", "tortilla", "cheese",
           "bread", "peanut butter", "banana", "butter")
# Crave words that promise texture, not just flavour (2).
CRAVE = ("crispy", "golden", "melted", "melts", "salty",
         "warm", "dark")
STOCK = ("gourmet", "artisanal", "elevate", "deconstructed")


def score(recipe):
    low = recipe.lower()
    total = 0
    total += 12 if "ingredients (3):" in low else 0
    total += 3 * min(3, low.count(") "))
    total += 3 * min(4, sum(s in low for s in STAPLES))
    total += 3 * min(4, sum(c in low for c in CRAVE))
    # A named minute count and one-pan cleanup are what make
    # it a 2 AM recipe instead of a recipe that mentions 2 AM.
    total += 6 if "minutes" in low else 0
    total += 6 if "one pan" in low or "same spoon" in low else 0
    # Cold leftover rice crisps better than fresh: a tested
    # detail, and proof the recipe uses what is already there.
    total += 4 if "fridge-cold" in low else 0
    total += 5 if "2 am" in low or "midnight" in low else 0
    total -= 15 * sum(s in low for s in STOCK)
    total -= abs(len(recipe) - 420) // 60
    if len(recipe) + 1 > LIMIT:
        total -= 200
    return total


def pick():
    return sorted(CANDIDATES, key=lambda c: (-score(c), c))[0]


def main():
    recipe = pick()
    assert 1 <= len(recipe) + 1 <= LIMIT
    payload = recipe + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    print(recipe)


if __name__ == "__main__":
    main()
