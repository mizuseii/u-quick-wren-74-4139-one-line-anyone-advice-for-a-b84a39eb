#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — make.fun program/v1 entry.

Writes one line of advice for someone starting over to /output/entry.txt.
Deterministic, no network, no randomness: the same bytes on every run.
The line is a single fixed string, so there is no input to validate and
no way for two runs to differ.
"""

import os

LINE = (
    "Start with the smallest honest step \u2014 make the bed, send the email "
    "\u2014 and let one finished thing pull the next."
)

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line must be 1-120 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
