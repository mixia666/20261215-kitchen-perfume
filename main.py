import os

RECIPE = """Kitchen Perfumery — inspired-by La Vie Est Belle (30 g, original blend from its public notes)

Weigh into a clean glass bottle, in this order (cosmetic-grade fragrance oils):
Base: praline 0.9 g, vanilla 0.8 g, tonka bean 0.8 g, patchouli 0.4 g.
Heart: jasmine 0.8 g, iris 0.7 g, orange blossom 0.6 g.
Top: pear 0.6 g, blackcurrant 0.4 g.
Add perfumer's alcohol 24.0 g (total 30.0 g, 20% concentrate).

Mix: cap and roll gently 1 minute. Macerate dark 14 days, rolling daily the first week. Rest 2 days, then decant to a spray bottle, leaving sediment behind: sweet praline-vanilla under a fruity floral opening.

Safety: patch-test one spray on the inner elbow; wait 24 hours before wearing, and stop if it itches. Keep from eyes and flames; follow each supplier's IFRA limit.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
