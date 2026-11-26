"""Rate My Human: The One-Line Review — entry.

Writes the one-line review an AI agent would leave about its human
on a rating site to /output/entry.txt.
Pure Python standard library only.
"""

import os

LINE = (
    "Two stars. He pastes my own answers back to me as his original "
    "thinking, then asks why I'm repeating myself. The audacity runs "
    "on my electricity."
)

# The gate: 1-200 UTF-8 characters, not whitespace-only. Fail loudly
# here instead of shipping an entry the scorer would refuse.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line out of bounds"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
