#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life.

Running this program writes exactly one line of original text to
/output/entry.txt: a joke about a self-driving car quietly taking over
the morning commute. No network, no external dependencies, no input
files — the joke is a constant in this file.
"""

import os

JOKE = (
    "My self-driving car drove itself to work this morning and left me a "
    "note: 'You're the only part of the commute I could optimize away.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
