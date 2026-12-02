import os

ENTRY = """One Pound, One Perfect Banana Cake.
You need: 1 lb (454 g) plain flour, 1 lb (454 g) butter, 1 lb (454 g) caster sugar, 1 lb (454 g) eggs (~8 large), 1 lb (454 g) very ripe bananas (~3 large, black-freckled), 2 tsp baking powder, pinch of salt.
1. Oven 175\u00b0C (350\u00b0F); grease and line a 23 cm loaf tin.
2. Beat butter and sugar 3\u20134 min until pale and fluffy.
3. Beat in eggs one at a time, stir in mashed bananas.
4. Fold in flour, baking powder and salt until combined.
5. Bake 55\u201365 min until golden; skewer clean, top springs back. Cool 10 min in tin.
Tight, buttery, damp crumb; warm banana sweetness in every bite, smelling of caramelised banana.
Variations: (1) Chocolate ripple \u2014 swap 60 g flour for cocoa, fold in dark chocolate chunks. (2) Spiced crumble \u2014 cinnamon-sugar pecan crumble on top before baking.
Tips: (1) Moist crumb \u2014 stop at the last flour streak. (2) Even rise \u2014 room-temp eggs and butter; oven shut 30 min. (3) Banana flavour \u2014 only bananas so ripe they are nearly black."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
