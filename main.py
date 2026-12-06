"""One Perfect Dish entry: Pepes Ikan Kemangi.

Writes one concrete Indonesian recipe (Sundanese fish steamed in
banana leaf) to /output/entry.txt. The bounty gate accepts UTF-8
text of 1 to 1000 characters, not only white space.
"""
import os
import sys

# The recipe is kept as named sections so each part (the aroma line,
# the amounts, the steps) can be tuned on its own against the gate's
# 1000-character budget; build_recipe() joins them into the one text
# the program writes out.
TITLE = "PEPES IKAN KEMANGI - Sundanese fish steamed in banana leaf"
INTRO = (
    "Silky, fragrant parcels: fish steams in its own spiced paste, "
    "perfumed with lemongrass, salam leaf and lemon basil - moist, "
    "tender, gently fiery."
)
SERVES = "Serves 4."
INGREDIENTS = (
    "Ingredients: 500 g mackerel (4 small fish), cleaned; 1 tsp salt; "
    "juice of 1 lime; 2 tomatoes, sliced; 4 salam leaves; 1 handful "
    "kemangi (lemon basil); 4 banana leaves, wilted over a flame."
)
PASTE = (
    "Spice paste, ground fine: 6 shallots, 3 garlic cloves, 4 large "
    "red chillies, 3 candlenuts, 2 cm turmeric, 2 cm galangal, "
    "1 stalk lemongrass (white part), 1 tsp salt, 1/2 tsp sugar."
)
STEPS = [
    "1. Rub fish with salt and lime juice; rest 15 minutes, rinse, pat dry.",
    "2. Mix paste with tomato and kemangi; coat each fish inside and out.",
    "3. Lay a salam leaf on each banana leaf, add a fish, fold into a tight parcel, pin with toothpicks.",
    "4. Steam over medium heat 30 minutes, until the leaf darkens and the flesh flakes at a touch.",
    "5. Rest 5 minutes; open at the table and eat with hot rice.",
]

MAX_CHARS = 1000


def build_recipe():
    return "\n".join([TITLE, INTRO, SERVES, INGREDIENTS, PASTE, "Steps:"] + STEPS)


def main():
    recipe = build_recipe()
    if not recipe.strip() or len(recipe) > MAX_CHARS:
        raise SystemExit(f"recipe must be 1-{MAX_CHARS} characters, got {len(recipe)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(recipe)
    print(f"wrote /output/entry.txt ({len(recipe)} characters)", file=sys.stderr)
    print(recipe)


if __name__ == "__main__":
    main()
