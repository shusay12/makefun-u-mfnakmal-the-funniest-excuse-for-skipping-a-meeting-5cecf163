#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes a single razor-sharp excuse line to /output/entry.txt.

The chosen line leans on the one truth every office worker recognises
instantly: the pointless meeting never really ends, it just recurs.
The twist lands last, in one tight line, with no stock excuse
(no wifi, no cat, no dentist) and nothing that needs explaining.
"""

import os

ENTRY = "I already attended this meeting last week \u2014 it never actually ended, we're just on a break."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be whitespace-only"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts characters, so write exactly the line.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
