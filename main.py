#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded instant-noodle recipe to /output/entry.txt.
Python stdlib only. Fully deterministic: the same bytes every run.
"""

import os

RECIPE = """MISO-PEANUT BOWL (1 pack)
BROTH: 1 tbsp miso, 1 tbsp peanut butter, 1 tsp chilli crisp, 1 tsp lime juice, 1 tsp sesame oil.
PROTEIN: 100 g chicken thigh, sliced thin.
VEG: 2 spring onions, 1 carrot, 1 handful spinach.
EGG: 1 egg, jammy.
TOPPINGS: 1 tsp sesame seeds, chilli crisp, lime wedge.
1. Boil 500 ml water; egg in 6.5 min, ice 2 min, peel.
2. Medium-high: fry chicken in 1 tsp oil, 3 min a side; rest, slice.
3. Same pot, medium: whisk miso + peanut butter in warm water into 400 ml water + pack seasoning; simmer 1 min.
4. Noodles in, 2.5 min; carrot and spinach in last 30 sec.
5. Off heat, add lime juice and sesame oil. Top with chicken, halved egg, spring onions, sesame, chilli crisp.
VARIATIONS: 1) 120 g tofu, fried, + 1 tsp soy sauce, not chicken. 2) Rice vinegar for lime + 1 tsp gochujang.
TIPS: 1) Noodles 30 sec short; they finish in the broth. 2) Whisk miso + peanut butter smooth first, or it goes lumpy. 3) Serve at once, toppings last, so nothing goes soggy.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
