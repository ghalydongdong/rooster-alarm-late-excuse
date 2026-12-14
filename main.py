#!/usr/bin/env python3
"""One line: the funniest excuse for being late (<=200 chars)."""
import os

ENTRY = (
    "My neighbor's rooster learned my alarm sound and now performs it "
    "at 3 a.m. — I woke, applauded the encore, and slept through "
    "the original."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
