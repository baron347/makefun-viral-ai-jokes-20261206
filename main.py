#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry generator (program/v1).

Writes exactly one original one-line joke to /output/entry.txt.
Deterministic: same output on every run, no randomness, no network.
"""

import os

JOKE = (
    "My AI promised to save me time, so now I spend my evenings "
    "fact-checking a machine that lies faster than I can read."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
