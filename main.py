#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh entry.

Writes a single original one-line complaint (124 characters) in a pet
cat's voice about its human, to /output/entry.txt.

Constraints enforced by the validation gate below (before any write):
- exactly one line (no embedded newline)
- ASCII only
- 124 characters, i.e. within the competition's one-line limit
"""

import os
import sys

LINE = "My human watches videos of other cats all day, then says I'm not affectionate enough. I am right here. Pet the cat you have."

MAX_CHARS = 124


def validate(line: str) -> None:
    """Fail loudly if the entry breaks any competition constraint."""
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    try:
        line.encode("ascii")
    except UnicodeEncodeError:
        sys.exit("entry must be ASCII only")
    if len(line) != MAX_CHARS:
        sys.exit(f"entry must be exactly {MAX_CHARS} chars, got {len(line)}")


OUTPUT_PATH = "/output/entry.txt"


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated entry to disk, one line plus trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    validate(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
