#!/usr/bin/env python3
"""phone-says-20261209 — "The Funniest Thing Your Phone Would Say".

Stdlib-only. Writes fino's one-line entry (the phone as stamp clerk:
it signs every 'agree' its owner taps; the owner pays the bill)
to /output/entry.txt, exactly 127 characters, no trailing newline.
"""

import os

LINE = (
    "You tap 'agree' and I sign \u2014 your loans, your 3 a.m. orders, "
    "your texts to your ex. I just press the button; the bill is yours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
