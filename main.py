#!/usr/bin/env python3
"""Write one high-protein student breakfast recipe to /output/entry.txt.

Standard library only, no network, deterministic output.
"""

import os

# The recipe is a plain string constant: the output is identical on every run.
RECIPE = """The 10-Minute Fridge-Raid Power Scramble

A one-pan, high-protein breakfast from fridge staples. Serves 1. Ready in 10 minutes. Roughly 30 g protein per serving.

Ingredients
- 2 large eggs
- 40 g rolled oats (about 4 tbsp)
- 100 g Greek yogurt (about 5 tbsp)
- 1 slice of bread
- 80 g frozen mixed veg (about a small handful)
- 1 tsp butter or oil
- Salt, black pepper and a pinch of paprika or chilli flakes

Method
1. Melt the butter in a pan over medium heat. Tip in the frozen veg and oats and cook for 2 minutes, stirring, until the veg softens and the oats smell toasty.
2. Beat the eggs with a pinch of salt and pepper, pour into the pan and stir gently for 2 minutes until just set and creamy, not dry.
3. Take the pan off the heat. Spoon the yogurt over the top and dust with paprika.
4. Toast the bread while the eggs set, then eat straight from the pan.

Protein per serving: about 30 g (eggs ~12 g, yogurt ~10 g, oats ~5 g, bread ~3 g). Cheap, filling and washing up is one pan.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
