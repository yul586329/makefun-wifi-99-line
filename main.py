"""Wi-Fi at 99% one-liner entry."""

import os
from pathlib import Path

ENTRY = "I carried your 40GB at full speed for six hours; the last 1% is where I keep my self-respect."
MAX_LENGTH = 180


def validate(text):
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry exceeds {MAX_LENGTH} characters: {len(text)}")
    return text


def main():
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
