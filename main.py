#!/usr/bin/env python3
"""Santa's Late Delivery Excuse entry.

Writes one deterministic line to /output/entry.txt.
The gate is UTF-8 text of 1 to 140 characters.
"""

import os

ENTRY = (
    "Ho ho, sorry I'm late: the reindeer unionised, and Rudolph "
    "now insists on a cocoa break at every chimney."
)


def main() -> None:
    # Self-check the 1-140 character gate before writing anything.
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
