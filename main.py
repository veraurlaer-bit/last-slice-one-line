#!/usr/bin/env python3
"""Last Slice, One Line -- make.fun entry.

Writes a single one-liner, in the voice of the last slice of pizza
nobody took, to /output/entry.txt.
"""

LINE = (
    "Seven slices went to the party, I stayed in the box \u2014 "
    "now the fridge light is my spotlight and the cheese has "
    "gone stiff with resentment."
)


import os


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
