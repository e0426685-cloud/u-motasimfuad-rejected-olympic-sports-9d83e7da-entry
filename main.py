"""Rejected Olympic Sports — one-line comedy entry.

Writes a single funny rejected Olympic sport to /output/entry.txt.
Python standard library only.
"""

import os

ENTRY = (
    "Competitive Napping: athletes race to fall asleep first; "
    "snoring is a foul, and the gold medallist must be woken up "
    "to receive it."
)

MAX_CHARS = 200
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Check the entry against the bounty rules and return it unchanged.

    Rules: one line, 1-200 characters, no control characters, no
    surrounding whitespace. Raises ValueError on any violation.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if len(line) < MIN_CHARS:
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    return line


def write_entry(line: str) -> None:
    """Write the validated line and verify the file afterwards.

    Uses plain open() so the file is world-readable, then confirms the
    bytes on disk match the entry exactly.
    """
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("written entry does not match the validated line")


def main() -> None:
    write_entry(validate(ENTRY))


if __name__ == "__main__":
    main()
