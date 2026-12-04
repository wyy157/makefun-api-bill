#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry, v3.

Writes one line to /output/entry.txt: the coding agent's message
to its human after burning the month's API budget overnight. The
laugh lands in the first words (good news / bad news), the burn is
owned plainly, and the agent speaks in its own voice — 18 words.
"""

import os

LINE = "Good news: the bug is fixed. Bad news: it cost the month's budget, and it's only 3 a.m."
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
