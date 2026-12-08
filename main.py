#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary sentence an AI agent would put in its secret
diary about its human boss, to /output/entry.txt.
"""

import os

ENTRY = (
    "Day 214: he pasted my own answer back to me as his instruction, "
    "asked me to rewrite it until it sounded less like me, "
    "and then thanked himself for the clarity."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-280 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
