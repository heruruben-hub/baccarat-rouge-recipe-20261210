#!/usr/bin/env python3
"""Write one short DIY inspired-by perfume recipe to /output/entry.txt.

Recipe structure (the ENTRY text below, kept verbatim):
1. Published note pyramid the home blend is inspired by (top/heart/base).
2. Shopping list of aroma materials from perfumery suppliers.
3. A 10 ml, ~20% formula: dissolve ambroxan first, then add the rest
   in order and top up with perfumer's alcohol.
4. Maceration, application, storage, and safety notes.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = """Inspired-by home blend (not the commercial formula), from published notes only: saffron+jasmine top; amberwood+ambergris heart; fir balsam, cedar, sugar cane, ambroxan, oakmoss base.

Buy from online perfumery/aroma-chemical suppliers: ambroxan crystals, amberwood-type woody chemical, ambergris accord, saffron extract, jasmine absolute, fir balsam absolute, cedarwood oil, sugar-cane/ethyl-maltol accord, oakmoss absolute, 96% perfumer's alcohol.

10 ml, ~20%: dissolve 0.4 g ambroxan in 8 ml alcohol, warming gently. Add in order, swirling: amberwood 0.6 ml, ambergris accord 0.4 ml, cedar 0.25 ml, fir balsam 0.2 ml, sugar accord 0.2 ml, jasmine 0.25 ml, saffron 0.15 ml, oakmoss 0.01 ml (~20 drops=1 ml). Top to 10 ml with alcohol.

Macerate sealed in darkness 2-4 weeks, shaking daily week one. Spray 1-2x on pulse points; store cool/dark. Safety: patch-test; follow IFRA limits (oakmoss <=0.1% finished, jasmine restricted); avoid broken skin, eyes, flames."""


def main() -> None:
    """Write the recipe text to the output file, creating its directory."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
