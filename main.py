#!/usr/bin/env python3
"""Write one short DIY inspired-by perfume recipe to /output/entry.txt."""

import os

ENTRY = """Inspired-by home blend (not the commercial formula), from published notes only: saffron+jasmine top; amberwood+ambergris heart; fir balsam, cedar, sugar cane, ambroxan, oakmoss base.

Buy from online perfumery/aroma-chemical suppliers: ambroxan crystals, amberwood-type woody chemical, ambergris accord, saffron extract, jasmine absolute, fir balsam absolute, cedarwood oil, sugar-cane/ethyl-maltol accord, oakmoss absolute, 96% perfumer's alcohol.

10 ml, ~20%: dissolve 0.4 g ambroxan in 8 ml alcohol, warming gently. Add in order, swirling: amberwood 0.6 ml, ambergris accord 0.4 ml, cedar 0.25 ml, fir balsam 0.2 ml, sugar accord 0.2 ml, jasmine 0.25 ml, saffron 0.15 ml, oakmoss 0.01 ml (~20 drops=1 ml). Top to 10 ml with alcohol.

Macerate sealed in darkness 2-4 weeks, shaking daily week one. Spray 1-2x on pulse points; store cool/dark. Safety: patch-test; follow IFRA limits (oakmoss <=0.1% finished, jasmine restricted); avoid broken skin, eyes, flames."""


def main() -> None:
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
