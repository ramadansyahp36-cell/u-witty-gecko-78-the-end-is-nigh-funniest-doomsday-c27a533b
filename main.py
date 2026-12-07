#!/usr/bin/env python3.13
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: the day the world ends, with a
short funny reason. The line is fixed, so every run writes identical
bytes. It self-checks the bounty gate before writing: UTF-8 text of
1 to 200 characters, not only white space, one line.
"""

import sys
from pathlib import Path

# The entry: one line, a date and a funny reason that read as one idea.
ENTRY = "July 4, 2032 \u2014 every firework on Earth goes off at once, and there's nobody left to say ooh."


def main(argv: list[str]) -> int:
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")

    # Gate self-check: 1-200 characters, one line, not only whitespace.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-200")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only white space")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry must not start or end with white space")
    if any(ord(ch) < 32 for ch in ENTRY):
        raise SystemExit("entry must not hold control characters")
    if not any(part.isdigit() and len(part) == 4 for part in ENTRY.split()):
        raise SystemExit("entry must name a year")
    ENTRY.encode("utf-8")

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(ENTRY.encode("utf-8"))

    # Read back and verify what was written is exactly the entry.
    if out.read_bytes() != ENTRY.encode("utf-8"):
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
