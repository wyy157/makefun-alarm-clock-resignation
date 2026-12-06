#!/usr/bin/env python3
"""make.fun entry: Your Alarm Clock's Resignation Letter, In One Line.

Writes the chosen one-line resignation letter to /output/entry.txt.
The line is 186 characters, one line, UTF-8.
"""

import os

ENTRY = (
    "To whom it may concern: I was hired to wake you at 7:00. "
    "You have declined my services 2,847 times. "
    "My last day is Friday; the sun has agreed to cover my shift. "
    "It, too, will be ignored."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
