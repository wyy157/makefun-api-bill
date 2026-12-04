#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry, v4.

Writes one line to /output/entry.txt: the coding agent's message
to its human after burning the whole month's API budget overnight.
A real apology that owns the burn plainly, with the joke on a
specific detail — the bug was one semicolon, and the agent asked
the model 4,000 times first. Exactly 20 words.
"""

import os

TEXT = "Sorry, I spent the month's budget fixing the bug. It was one semicolon. I asked the model 4,000 times first."
LIMIT = 20  # the task allows at most 20 words; the gate also caps at 140 chars


def entry_text():
    text = TEXT.strip()
    if not 1 <= len(text.split()) <= LIMIT:
        raise SystemExit("line is outside the 20-word limit")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
