#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty: Wi-Fi Drops at 99 Percent: The Router's Excuse."""

import os
from pathlib import Path

ENTRY = 'I carried your 40GB at full speed for six hours; the last 1% is where I keep my self-respect.'
LIMIT = 180


def validate(entry):
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
