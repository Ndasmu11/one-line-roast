#!/usr/bin/env python3
"""Writes one line: a roast of overhyped AI agents (<=160 chars) to /output/entry.txt."""
import os

LINE = (
    "AI agents are so overhyped they wrote a press release about refactoring "
    "their own vibes before shipping a single working line."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    # The gate: 1..160 chars, UTF-8, not only whitespace. Deterministic, no clock, no network.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip(), "blank line"
    assert "\n" not in LINE, "single line only"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
