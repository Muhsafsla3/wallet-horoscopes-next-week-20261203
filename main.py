#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — one line, at most 20 words.

The program writes next week's horoscope for a crypto wallet to
/output/entry.txt. The gate requires UTF-8 text of 1 to 140 characters,
a single line, not only whitespace.
"""

import os

# The entry: one line, under 20 words and 140 characters, written by hand.
ENTRY = "Next week your wallet finally pumps, right after you sell it to pay rent."

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text):
    """Check the entry against the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 140 characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry exceeds 20 words")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
