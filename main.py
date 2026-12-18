#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes the entry line to /output/entry.txt."""

import os

LINE = (
    "I open the fridge at midnight not to eat, just to check if the leftovers "
    "have forgiven me for what I did to their family at dinner."
)


def main() -> None:
    # Self-check against the exact gate: UTF-8 text, 1-280 characters,
    # not only white space.
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip(), "entry must not be only white space"
    LINE.encode("utf-8")  # raises if not encodable as UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

    # Read back and re-verify the gate on exactly what was written.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE
    assert 1 <= len(written) <= 280 and written.strip()


if __name__ == "__main__":
    main()
