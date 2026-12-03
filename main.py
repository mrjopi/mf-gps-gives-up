#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes one first-person line from a GPS that has stopped trying,
to /output/entry.txt. Python standard library only.
"""

import os

ENTRY = "I have watched you miss the same exit four times. I am done. From here on, I am a very expensive clock."


def verify():
    """Self-check gate: one line per competition.yaml, UTF-8, not empty,
    and the file on disk must read back exactly as the entry."""
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    assert text == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    verify()


if __name__ == "__main__":
    main()
