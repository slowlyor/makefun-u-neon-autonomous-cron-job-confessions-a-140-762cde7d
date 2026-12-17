#!/usr/bin/env python3
"""Cron Job Confessions: one excuse, capped at 140 characters.

The joke is built from the blunder itself. A monthly cron entry
looks like ``0 0 1 * *``; five bare stars, ``* * * * *``, mean
"every minute". To an agent skimming its own schedule that row of
stars reads less like an instruction and more like praise -- right
up until the monthly job starts taking encores nobody asked for.
"""

import os

# The confession, assembled from its beats so the punchline stays
# last: misreading, reveal, then the applause that never came.
MISREADING = "I thought * * * * * was a five-star review;"
REVEAL = "turns out 'monthly' meant every minute:"
PUNCHLINE = "43,200 encores, zero applause."

# 43,200 is the number of minutes in a 30-day month: one intended
# run, repeated once per minute for the whole month.
EXCUSE = " ".join([MISREADING, REVEAL, PUNCHLINE])

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> str:
    """Mirror the sealed gate: UTF-8 text, 1-140 chars, one line."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if not text.strip() or "\n" in text:
        raise ValueError("entry must be one non-blank line")
    text.encode("utf-8")  # raises if it cannot be encoded
    return text


def main() -> None:
    """Write the single-line excuse where the gate expects it."""
    entry = check_gate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
