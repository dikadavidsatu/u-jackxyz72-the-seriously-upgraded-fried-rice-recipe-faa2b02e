"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe — a smoky garlic-char upgrade of a
plain bowl of day-old jasmine rice, with exact amounts, timed steps and
heat levels, two variations and three tips — to /output/entry.txt.

No external dependencies, no network, no secrets. The recipe is a fixed
constant, so the program is fully deterministic: same bytes every run.
"""

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")

# Gate limits, named so the rule is visible at the top of the file.
MIN_CHARS = 1
MAX_CHARS = 1000

RECIPE = (
    "SMOKY GARLIC-CHAR FRIED RICE\n"
    "Start with 300 g (2 cups) cold day-old jasmine rice. Sauce: 15 ml "
    "light soy, 5 ml dark soy, 5 ml oyster sauce, 5 ml Shaoxing wine, "
    "1/2 tsp sugar, pinch white pepper — stir together.\n"
    "Heat wok on high till smoking; add 15 ml oil. Fry 80 g diced lap "
    "cheong 1 min, add 100 g shrimp 1 min. Push aside; scramble 2 eggs "
    "30 sec.\n"
    "Add 3 cloves minced garlic, 1 tbsp ginger, 20 g spring-onion whites; "
    "fry 30 sec. Add rice, press flat, leave 1 min to char. Toss 2 min.\n"
    "Add 80 g peas and carrots, pour sauce around the wok's edge, toss "
    "1 min till grains jump and smell smoky. Finish with 5 ml sesame oil "
    "and spring-onion greens.\n"
    "Variations: (1) Kimchi + 1 tbsp gochujang instead of lap cheong. "
    "(2) Pineapple + cashews, skip oyster sauce.\n"
    "Tips: (1) Separate grains: cold day-old rice, ripping-hot wok, never "
    "crowd it. (2) Smoky: let rice sit still to char; splash wine at the "
    "edge so it steams into smoke. (3) Never soggy: sauce at the edge, "
    "not on the rice; cook wet veg first."
)


def check_recipe() -> int:
    """Gate check: the entry must be UTF-8 text of 1 to 1000 characters,
    non-blank, and complete — exact amounts, timed steps with heat, two
    variations and three tips (separate, smoky, never soggy)."""
    n = len(RECIPE)
    if not MIN_CHARS <= n <= MAX_CHARS:
        raise ValueError(f"entry is {n} characters, must be {MIN_CHARS}-{MAX_CHARS}")
    if RECIPE.strip() == "":
        raise ValueError("entry must not be only whitespace")
    required = (
        "Sauce:",          # exact sauce amounts
        "lap cheong",      # protein
        "shrimp",          # protein
        "peas and carrots",  # vegetables
        "2 eggs",          # egg
        "garlic",          # aromatics
        "ginger",          # aromatics
        "1 min",           # timed steps
        "30 sec",          # timed steps
        "on high",         # heat level
        "Variations:",     # two variation ideas
        "Tips:",           # three tips
        "Separate grains",  # tip 1: separate
        "Smoky",           # tip 2: smoky
        "Never soggy",     # tip 3: never soggy
    )
    for marker in required:
        if marker not in RECIPE:
            raise ValueError(f"entry is missing required section: {marker}")
    if RECIPE.count("(1)") < 2 or RECIPE.count("(2)") < 2:
        raise ValueError("entry needs two variations and three tips")
    return n


def main() -> None:
    chars = check_recipe()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Read back and confirm the file holds exactly the checked recipe.
    with open(OUT_FILE, encoding="utf-8") as f:
        written = f.read()
    if written != RECIPE:
        raise ValueError("entry.txt does not match the checked recipe")
    print(f"wrote {chars}-character entry to {OUT_FILE}")


if __name__ == "__main__":
    main()
