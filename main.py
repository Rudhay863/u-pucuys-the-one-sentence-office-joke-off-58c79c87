#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original one-line joke about office life to /output/entry.txt.
The joke is a single sentence, under 200 characters.
"""

import os

JOKE = (
    "The new intern asked where the bathroom was, and three managers "
    "scheduled a meeting to align on the answer."
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
