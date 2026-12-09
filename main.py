#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — one-line entry.

The phone is the owner's stamp clerk: it presses 'agree' for them,
and the owner pays the bill.
"""

import os

LINE = "You tap 'agree' and I sign \u2014 your loans, your 3 a.m. orders, your texts to your ex. I just press the button; the bill is yours."


def check_gate(line):
    """Self-check: the line must satisfy the bounty gate before it is written."""
    assert line, "entry line is empty"
    assert line == line.strip(), "entry line has leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"


def main():
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
