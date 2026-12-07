#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes one forecast line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Python 3.13, standard library only.
Deterministic: no time, no randomness, no network.
"""

import os

ENTRY = "By Q3 2027, pawnshops will quote GPU hash rates beside gold, and families will split a 48-month buy-now-pay-later plan on groceries."


def main():
    # Gate self-check (competition gate: 1-140 chars, single line,
    # non-whitespace, UTF-8). The entry line itself is unchanged.
    assert 1 <= len(ENTRY) <= 140, "entry outside 1-140 char gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
