# SPDX-License-Identifier: MIT
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single sales-pitch line (at most 199 characters) to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

LINE = (
    # 137 characters: a beach-wedding pitch — the vampire finally has a
    # reason to face noon: walk his daughter down the aisle instead of
    # turning to ash on the sand. It sidesteps the standard coffin, mirror
    # and garlic jokes and gives the vampire a purchase he cannot refuse.
    "Your daughter's beach wedding is at noon — one coat of SPF 100 and "
    "you can walk her down the aisle instead of turning to ash on the sand."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
