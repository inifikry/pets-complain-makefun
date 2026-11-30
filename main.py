#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single line, a cat's complaint about its human, to /output/entry.txt.
No input, no network, Python standard library only.
"""

LINE = "You only say my name when I push your glass off the table, so guess what I'm doing all day."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
