#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Reads entry.txt, validates it is exactly one line of 1-199 characters,
and writes it to /output/entry.txt. Standard library only.
"""

import os
import sys

ENTRY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> int:
    with open(ENTRY_PATH, "r", encoding="utf-8") as f:
        text = f.read()

    # One line: strip a single trailing newline, then reject any other
    # line breaks so the entry is exactly one line.
    line = text[:-1] if text.endswith("\n") else text
    if "\n" in line or "\r" in line:
        print("entry.txt must contain exactly one line", file=sys.stderr)
        return 1
    if not line.strip():
        print("entry.txt must not be empty or only whitespace", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"entry is {len(line)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # The gate reads /output/entry.txt as UTF-8 text; the trailing
    # newline is standard for a text file and the line itself stays one line.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
