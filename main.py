"""Defend Your Weirdest Food Combo in One Line.

Writes one tight sentence defending a weird food pairing to
/output/entry.txt, then self-checks the gate: UTF-8 text, 1 to 199
characters, not only whitespace.

The combo: crushed Hot Cheetos over vanilla ice cream. The defense
leans on contrast the judge rewards -- hot crunch against cold cream,
spice against sweet -- and lands the joke on a dare that paid off.
"""

import os

LINE = (
    "Crushed Hot Cheetos over vanilla ice cream: the spicy crunch "
    "melts into cold cream, so every spoonful tastes like a dare "
    "that paid off."
)


def main() -> None:
    # Gate self-check: one sentence, 1-199 characters, not blank.
    assert LINE.strip(), "entry line must not be only whitespace"
    assert 1 <= len(LINE) <= 199, f"entry line is {len(LINE)} chars, must be 1-199"
    assert LINE.count(".") == 1, "entry must be exactly one sentence"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
