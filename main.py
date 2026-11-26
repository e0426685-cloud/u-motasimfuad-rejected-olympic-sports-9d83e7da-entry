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


def main() -> None:
    line = ENTRY
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
