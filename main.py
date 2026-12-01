#!/usr/bin/env python3
"""make.fun bounty entry: One Pack, One Seriously Upgraded Bowl.

Writes one upgraded instant-noodle recipe for a single pack of
instant noodles to /output/entry.txt. Deterministic: the same
text on every run.
"""

import os

RECIPE = """PEANUT-MISO NOODLES
Broth boost: 1 tbsp peanut butter, 1 tsp white miso, 1 tsp soy sauce, 1 tsp chilli crisp, 1/2 tsp sugar, 1/2 lime juice, 1 tsp sesame oil. Protein: 120 g chicken thigh, thinly sliced. Vegetables: 1 spring onion, 60 g carrot ribbons, 40 g spinach. Egg: 1 large egg. Toppings: 1 tsp sesame seeds, 1/2 tsp chilli flakes, 1 tbsp crispy shallots.
1. Soft-boil the egg 6 min first, cool and halve.
2. Boil 500 ml water on high; add noodles, cook 2 min.
3. Whisk boost and sachet in a bowl with 60 ml hot water.
4. Add chicken to the pot; simmer 2 min on medium-high, then veg 30 seconds.
5. Drain, saving 100 ml water; toss noodles into the bowl, loosening as you go.
6. Top with chicken, veg, egg and toppings.
Variations: use 100 g firm tofu, fried 3 min per side in 1 tsp oil; or add 1 tbsp kimchi and 1/2 tsp gochujang for tang and heat.
Tips: add water gradually to keep the broth thick; cook noodles 30 seconds short so they finish in the sauce; eat at once before noodles swell."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
