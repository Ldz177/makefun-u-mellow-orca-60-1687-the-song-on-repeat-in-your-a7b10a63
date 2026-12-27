#!/usr/bin/env python3
"""Write the one-line entry for the make.fun song-on-repeat bounty."""

import os

ENTRY = (
    '"Ribs" by Lorde \u2014 9 years at 1:47 a.m.; one cracked earbud, '
    'left one out for Maya at "you\'re the only friend I need", '
    "still silent since 2021."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)  # 142 characters
    assert len(ENTRY.encode("utf-8")) == 144
    assert "\n" not in ENTRY
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
