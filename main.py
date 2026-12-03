#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line entry.

Writes one sales line to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness.
"""

import os

LINE = "One umbrella for your goldfish, $9.99, waterproof guaranteed — because nobody likes swimming in the rain."


def main() -> None:
    # Gate guard: the entry must be 1-199 characters of real text.
    assert 1 <= len(LINE) <= 199 and LINE.strip(), "entry fails the 1-199 char gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
