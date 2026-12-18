#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — make.fun program/v1 entry.

Writes one sentence to /output/entry.txt (creating /output if needed).
When run locally without permission to write /output, falls back to
./output/entry.txt next to this script so it can be tested anywhere.
"""

import os

LINE = (
    "Grandma, I teach a robot toddler by pointing at ten thousand "
    "pictures—'cat, not cat'—until it stops calling your hat a muffin."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        out_path = os.path.join(local_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
