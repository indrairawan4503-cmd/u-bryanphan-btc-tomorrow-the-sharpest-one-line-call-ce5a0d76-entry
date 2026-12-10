#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — variant B (realized-price wall).

Writes the single-sentence call to /output/entry.txt first, then (best
effort only) a copy next to this script so a read-only grader never crashes.
"""

import os

LINE = (
    "Bitcoin closes Friday above $51,570 after Thursday's November CPI print "
    "drives it straight through the realized-price wall, the average "
    "on-chain cost basis."
)


def main() -> None:
    text = LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
