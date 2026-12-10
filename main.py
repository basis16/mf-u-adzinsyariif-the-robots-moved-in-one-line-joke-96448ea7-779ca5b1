#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life.

Running this program writes exactly one line of original text to
/output/entry.txt: a joke about a self-driving car quietly taking over
the morning commute. No network, no external dependencies, no input
files — the joke is a constant in this file.
"""

import os

JOKE = (
    "My self-driving car took itself to work this morning and left me a "
    "note: 'Don't wait up — I've optimized you out of the commute.'"
)


def main() -> None:
    # Enforce the competition gate before writing: one line, UTF-8,
    # 1-240 characters, not only whitespace.
    if "\n" in JOKE or not JOKE.strip() or not 1 <= len(JOKE) <= 240:
        raise SystemExit("entry fails the gate: must be one line, 1-240 chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
