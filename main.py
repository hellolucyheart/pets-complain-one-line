#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — entry program.

Writes a single original complaint, in a cat's voice, to /output/entry.txt.

The line is a genuine pet grievance with a twist: the cat knocks the
human's phone off the counter, watches the human dive for it like a
child, and delivers the punchline — the phone is not the child, the
cat is. One tight line, no setup, no filler.

Standard library only. No network, no randomness, fully deterministic:
every run writes the exact same bytes.
"""

import os

ENTRY = (
    "I knocked your phone off the counter and watched you dive for it "
    "like it was one of your children. It is not. I am."
)


def main() -> None:
    # Self-check against the competition gate before writing: the entry
    # must be UTF-8 text of 1 to 140 characters, a single line, and not
    # only white space. Fail loudly instead of handing in an invalid file.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate allows 1-140")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-blank line")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
