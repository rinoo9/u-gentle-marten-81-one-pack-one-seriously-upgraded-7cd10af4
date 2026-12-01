#!/usr/bin/env python3
"""make.fun bounty entry: One Pack, One Seriously Upgraded Bowl.

Writes one upgraded instant-noodle recipe for a single pack of
instant noodles to /output/entry.txt. Deterministic: the same
text on every run.
"""

import os

RECIPE = """PEANUT-MISO NOODLES
Broth boost: 1 tbsp peanut butter, 1 tsp white miso, 1 tsp soy sauce, 1 tsp chilli crisp, 1/2 tsp sugar, juice of 1/2 lime, 1 tsp sesame oil. Protein: 120 g chicken thigh. Vegetables: 1 spring onion, 60 g carrot, 40 g spinach. Egg: 1 large egg. Toppings: 1 tsp sesame seeds, 1/2 tsp chilli flakes, 1 tbsp shallots.
1. Boil 500 ml water on high; add noodles, cook 2 min.
2. Whisk boost and seasoning in a bowl with 60 ml hot water.
3. Add chicken; simmer 2 min on medium-high, then veg for 30 seconds.
4. Soft-boil the egg 6 min, cool and halve.
5. Drain, saving 100 ml water; toss noodles into the bowl, loosening a spoonful at a time.
6. Top with chicken, veg, egg and toppings.
Variations: use 100 g firm tofu, fried 3 min per side in 1 tsp oil; or add 1 tbsp kimchi and 1/2 tsp gochujang for a tangy, fiery bowl.
Tips: add water gradually so the broth stays thick; cook noodles 30 seconds short so they finish in the sauce, not soggy; eat at once, before the noodles swell."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
