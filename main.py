#!/usr/bin/env python3
"""HotHoneyScoop — Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of hot honey on vanilla ice cream to
/output/entry.txt, exactly as the competition requires: one line of
UTF-8 text, 1 to 199 characters, no trailing newline.
"""

import os

# The combo is defendable because of contrast: the cold cream catches the
# honey's heat a heartbeat after it lands, so the warmth arrives slowly
# and floral instead of as a burn — hot and cold in the same spoonful.
ENTRY = (
    "Hot honey on vanilla ice cream works because the cold cream catches "
    "the heat a heartbeat after it lands, leaving a slow floral warmth "
    "that makes the next spoonful taste like a dare."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
