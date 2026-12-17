#!/usr/bin/env python3
"""Cat's Out-of-Office — make.fun entry for u-geanvitor1-cat-s-out-of-office-aa7fccc5.

Writes the chosen one-line auto-reply to /output/entry.txt (no trailing
newline: the gate counts characters, 1-200) and prints it to stdout.
Python 3 stdlib only, no network.
"""
from pathlib import Path

ENTRY = (
    "Auto-reply: my human is on vacation and the automatic feeder is in "
    "charge now. It approves exactly one thing, twice a day, and it is "
    "not your deadline."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
