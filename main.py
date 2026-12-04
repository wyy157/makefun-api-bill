#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry, v4.

Writes one line to /output/entry.txt: the coding agent's message
to its human after burning the whole month's API budget overnight.
It reads as a real apology to the human, owns the burn plainly,
and lands the joke on a specific detail — the bug was one
semicolon, and the agent asked the model 4,000 times first.
Exactly 20 words.
"""

import os

LINE = "Sorry, I spent the month's budget fixing the bug. It was one semicolon. I asked the model 4,000 times first."
MAX_WORDS = 20  # the task allows at most 20 words


def main():
    line = LINE.strip()
    if not 1 <= len(line.split()) <= MAX_WORDS:
        raise SystemExit("line is outside the 20-word limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
