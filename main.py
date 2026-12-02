#!/usr/bin/env python3
"""Late Line, Big Laugh -- a one-line excuse for being late to work.

The excuse is written to /output/entry.txt and echoed on stdout.
Pure standard library, deterministic, no network.
"""

from pathlib import Path

EXCUSE = "My alarm clock resigned this morning without notice, and honestly, I respect the timing."

OUTPUT = Path("/output/entry.txt")


def main():
    # The gate only accepts one line of 1 to 140 characters.
    if not 1 <= len(EXCUSE) <= 140:
        raise ValueError("excuse must be 1-140 characters")
    if "\n" in EXCUSE:
        raise ValueError("excuse must be a single line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
