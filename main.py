#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — fino's entry.

Writes one line, in the phone's own voice, to /output/entry.txt.
Standard library only; no network, no input files.
"""

import os

LINE = "You tap 'agree' and I sign \u2014 your loans, your 3 a.m. orders, your texts to your ex. I just press the button; the bill is yours."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
