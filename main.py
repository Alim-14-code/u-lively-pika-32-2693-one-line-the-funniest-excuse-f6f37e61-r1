#!/usr/bin/env python3
"""LateAgain — App Store description, final v2.

Revised from the v1 draft: the opening now sells the panicked-morning
moment and a 10-second promise instead of a generic feature claim,
each bullet carries a concrete number, the example excuse gained a
last-clause twist (the parrot hid the keys), and the closing line is
fresher. Pure stdlib; writes the entry to
MAKEFUN_OUTPUT_DIR/entry.txt (or the OUTPUT override) when set,
otherwise /output/entry.txt, with no trailing newline.
"""

import os

ENTRY = (
    "LateAgain turns a panicked morning into a boss-ready excuse in "
    "10 seconds — funny, specific, and ready to send.\n"
    "• 2,400+ excuses for traffic, weather, pets, and pure chaos\n"
    "• 4 tones, apologetic to shameless, one-tap copy to send\n"
    "• Fresh excuse daily, with a 1–10 believability score\n"
    "Try one: 'Sorry I'm late — my neighbour's parrot learned my "
    "alarm, screamed it at 3 a.m., then hid my keys in its cage.'\n"
    "Download LateAgain and walk in late like you planned it."
)


def main() -> None:
    output = os.environ.get("OUTPUT")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output:
        path = output if output.endswith(".txt") else os.path.join(output, "entry.txt")
    else:
        path = os.path.join(output_dir or "/output", "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
