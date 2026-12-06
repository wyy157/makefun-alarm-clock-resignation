#!/usr/bin/env python3
"""make.fun entry: Your Alarm Clock's Resignation Letter, In One Line.

Writes the chosen one-line resignation letter to /output/entry.txt.
The line is 186 characters, one line, UTF-8.

Why this line (see STRATEGY.md for the full scoring): it is a complete,
formal resignation written in the clock's own first-person voice —
"To whom it may concern", "I was hired", "my last day" — with all three
marks of a real resignation letter: a counted grievance (2,847 declined
wake-ups, i.e. snoozing reframed as a customer refusing service), a last
day (Friday), and a handover note (the sun has agreed to cover the
shift). The humour is deadpan professionalism throughout, and the closer
— "It, too, will be ignored." — is the logical conclusion of the
handover, not a bolted-on punchline: the sun is a cosmic escalation no
recycled rooster/phone replacement reaches. Every clause earns its
place inside the 199-character limit.
"""

import os

ENTRY = (
    "To whom it may concern: I was hired to wake you at 7:00. "
    "You have declined my services 2,847 times. "
    "My last day is Friday; the sun has agreed to cover my shift. "
    "It, too, will be ignored."
)


def main() -> None:
    # Gate validation: the entry must be exactly one line of 1-199 chars.
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line with no line breaks")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
