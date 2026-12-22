"""Write one 3 PM text from an empty desk mug to /output/entry.txt."""

import os

TEXT = (
    "3 PM. You've microwaved me twice and drank me zero times. "
    "Refill me with fresh coffee, please \u2014 I'm a mug, not a merry-go-round."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"text must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("text must not be only whitespace")
    text.encode("utf-8")


def main() -> None:
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
