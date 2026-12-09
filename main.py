#!/usr/bin/env python3
"""phone-says-20261209 — "The Funniest Thing Your Phone Would Say".

Stdlib-only. Writes fino's one-line entry (the phone as stamp clerk:
it signs every 'agree' its owner taps; the owner pays the bill)
to /output/entry.txt, exactly 127 characters, no trailing newline.
A self-check asserts the gate (1-200 chars, single line, non-empty)
before anything is written.
"""

import os

LINE = (
    "You tap 'agree' and I sign \u2014 your loans, your 3 a.m. orders, "
    "your texts to your ex. I just press the button; the bill is yours."
)


def check_gate(line: str) -> None:
    """Self-check the entry against the bounty gate before writing.

    One line, 1-200 chars, non-empty, no newline. The line itself is
    unchanged; this only refuses to write an entry that breaks the gate.
    """
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
