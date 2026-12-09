#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun entry.

Writes one funny excuse for arriving late (126 characters, within the
140-character cap, a single sentence) to /output/entry.txt. Deterministic:
the same line every run, no network, no input files, no secrets.
"""

import os

LINE = "Sorry I'm late — my alarm went off, my phone died, and my cat sat on the charger in what I can only call a coordinated attack."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
