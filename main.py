"""Good Girl inspired kitchen perfumery recipe, first draft after Gemini review.

Gemini's structure was sound, so the grams were rebalanced to a
100 g batch a beginner can weigh, with curing and patch test kept."""

import os

LINE = (
    "Midnight Velvet (inspired-by, 100 g): bitter almond oil 3 g, coffee CO2 5 g, tuberose absolute 9 g, jasmine sambac absolute 8 g, tonka bean absolute 7 g, cacao absolute 10 g, vanilla oleoresin 6 g, perfumer's alcohol 52 g. Warm the absolutes in a water bath until pourable, add almond and coffee, then alcohol; stir with glass, never metal. Seal in amber glass, macerate 4 weeks in a dark cupboard, shaking daily the first week. Cure 2 more weeks undisturbed, then strain through a coffee filter. Patch-test one drop on the inner elbow for 24 hours before wearing; keep away from flame and broken skin."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 1000, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
