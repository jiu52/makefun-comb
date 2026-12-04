"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes one original single-line sales pitch (max 199 characters)
to /output/entry.txt.
"""

import os

ENTRY = "Sir, this comb isn't for your hair — it's for your confidence: one smooth stroke, just $5, and everyone will know the man who needs no hair still owns the room."


def main():
    if len(ENTRY) > 199:
        raise ValueError(f"Entry too long: {len(ENTRY)} characters, must be <= 199")
    if "\n" in ENTRY:
        raise ValueError("Entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
