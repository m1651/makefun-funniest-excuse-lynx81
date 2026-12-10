#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line of text (max 120 characters) to /output/entry.txt.
The excuse is a single, original, human-sounding line.
"""

import os

EXCUSE = "My bed took me hostage this morning and only released me after I promised to be back by six."


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
