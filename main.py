#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

A DIY kitchen-ingredients perfume inspired by the iris, praline,
vanilla, patchouli and pear/blackcurrant profile of Lancôme's
La Vie Est Belle. This is an original home recipe, not the real
product and not affiliated with Lancôme.
"""

import os

ENTRY = """Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe
A sweet, powdery kitchen perfume echoing iris, praline and vanilla.
Base: 30 ml plain vodka or perfumer's alcohol in a clean glass spray bottle.
Add 1 tsp vanilla extract and 1/2 tsp almond extract for praline warmth.
Add 1/4 tsp strained cocoa or coffee extract; never loose powder, it clogs.
Stir in 6 drops patchouli essential oil if you have it, for earthy depth.
Add 4 drops iris/orris or violet-leaf fragrance oil for the powdery heart.
Brighten with 3 drops pear flavouring and 2 drops blackcurrant flavouring.
Optional: 2 drops bergamot or lemon essential oil for a sparkling opening.
Add 3 drops vegetable glycerin as a fixative so the sweetness lasts longer.
Cap tightly, shake gently, then macerate in a cool dark cupboard 7-14 days.
Shake once daily; if cloudy, let it settle, then decant the clear top layer.
Apply 1-2 sprays to wrists or neck; reapply after 3-4 hours as it fades.
Safety: patch-test on the inner elbow first and wait 24 hours before use.
Keep away from eyes, broken skin, children and pets; stop if irritation occurs.
Alcohol is flammable: keep away from flames and heat, and store upright.
This is a homemade inspired-by scent, not Lancôme La Vie Est Belle itself."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
