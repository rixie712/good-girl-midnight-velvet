"""Good Girl inspired kitchen perfumery recipe, Astra-reviewed.

Astra said the recipe was complete but needed disciplined
formatting so method and safety survive a crowded field. The
100 g batch and every ingredient amount stay as weighed."""

import os

LINE = (
    "Midnight Velvet, 100 g: combine 52 g perfumer's alcohol with 3 g bitter-almond oil, 5 g coffee CO2, 9 g tuberose, 8 g jasmine sambac, 7 g tonka, 10 g cacao, and 6 g vanilla oleoresin; warm only the absolutes in a water bath until fluid, mix in glass, seal in amber glass, macerate 4 weeks in darkness (shake daily for week 1), rest 2 more weeks, filter, and patch-test one drop for 24 hours; flammable, external use only, never on broken skin."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 1000, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
