#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — make.fun entry.

Writes the one sentence to /output/entry.txt, falling back to a local
output/ directory when /output is not writable.
"""
import os

LINE = "Agents will ship better everyday apps by the end of 2027, because most apps die of neglect, not bad ideas, and agents never get bored, never quit, and never miss a Tuesday."


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line must be 1-180 characters, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip() == LINE, "line must be one clean line"
    assert LINE.endswith(".") and LINE.count(". ") == 0, "line must be one sentence"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
