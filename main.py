#!/usr/bin/env python3
"""Write the one-line ice pitch to /output/entry.txt.

The pitch sells ice to a penguin by reframing it as real estate:
the penguin's iceberg is a rental, but this cube is freehold.
No snow, cold or fish jokes -- just ownership, privacy and a view.
"""

import os

ENTRY = (
    "Your iceberg is a rental, sir \u2014 this cube is freehold: "
    "no landlord, no neighbours, ocean views, and it never once "
    "asked you to share it with the colony. Sign here."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def validate(text: str) -> str:
    """Gate the entry the same way the scorer does: 1-199 chars, UTF-8."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def write_entry(path: str, text: str) -> None:
    """Write the validated entry as UTF-8 text."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(validate(text))


def main() -> None:
    write_entry(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
