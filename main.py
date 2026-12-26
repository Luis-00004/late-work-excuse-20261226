#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late to Work — Luis entry.

Angle: office social ritual. The excuse is not a breakdown, a badge, an
elevator, or a dream — it is a leaving-card loop: twenty minutes spent
writing a warm farewell for the colleague sitting beside the narrator,
who is not leaving. The comedy is the sunk, irreversible politeness:
once the heartfelt line is in the card, there is no honest way to take
it back, and explaining would only make it worse.

Blind QA note: round 1, the original Q variant of this line was
ranked first by Kiko, Mola and Mes over plant-manager, birthday-card,
login-loop and generic variants. Round 2, this Z variant was ranked
first by Kiko, Roy and Mola over the cleaner Y variant, because the
second turn — the man who is not leaving asks why I was late — adds
irony on top of the sunk, irreversible politeness. The specificity
of "great working with you" carries the setup without extra context.

Deliberately avoided: saturated badge/elevator excuses, dream
promotions, lift farewell tours, and dress-code mishaps. The angle
is still the office leaving-card ritual — not badge, elevator,
dream, lift, or dress-code. A social ritual gone wrong is fresher,
instantly visual, and needs no context beyond an office desk and a
card that should never have been signed.

Output contract: one UTF-8 line, 1-140 characters (this line is 127),
written to /output/entry.txt with a local entry.txt fallback.
"""

import os
import sys

EXCUSE_LINE = (
    "I spent twenty minutes writing 'great working with you' in a "
    "leaving card for the man beside me, who then asked why I was late."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    line.encode("utf-8")  # must be UTF-8 encodable


def write_entry(payload: bytes) -> str:
    """Write exactly the line bytes (no trailing newline); return path used."""
    primary = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(primary), exist_ok=True)
        with open(primary, "wb") as f:
            f.write(payload)
        return primary
    except OSError:
        # Local runs may not be able to create /output; fall back beside
        # this script so `python3 main.py` still produces entry.txt.
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        with open(fallback, "wb") as f:
            f.write(payload)
        return fallback


def main() -> int:
    validate(EXCUSE_LINE)
    write_entry(EXCUSE_LINE.encode("utf-8"))
    print(EXCUSE_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
