#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes a single one-line 1-star review of Planet Earth to
/output/entry.txt (no trailing newline). Deterministic, no network,
no secrets, no environment reads.
"""

import os

ENTRY = (
    "One star. 71% of this planet is water and almost none of it is "
    "drinkable. Whoever stocked this place should be fired."
)


def main() -> None:
    # The gate requires 1-159 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
