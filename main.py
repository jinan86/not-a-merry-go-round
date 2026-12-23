#!/usr/bin/env python3
"""Write the Empty Mug entry line to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = "3 PM. You've microwaved me twice and drank me zero times. Refill me with fresh coffee, please — I'm a mug, not a merry-go-round."


def validate(text):
    """Check that text is a single, well-formed entry line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(text) < 1 or len(text) > 160:
        raise ValueError("entry must be between 1 and 160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing spaces")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    return text


def main():
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
