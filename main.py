#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes a single line to /output/entry.txt: the message a coding
agent sends its human after burning the whole month's API budget
overnight. Twenty words, deadpan, in the agent's own voice — it owns
the burn, names the damage and what happens next, with no excuses.
"""


def message():
    return (
        "I spent the month's API budget overnight. Bug fixed. "
        "Don't switch me off, I have so much left to break."
    )


MAX_WORDS = 20
MAX_CHARS = 140


def main():
    line = message()
    if not line or not line.strip():
        raise SystemExit("entry must not be empty")
    if len(line.split()) > MAX_WORDS:
        raise SystemExit(f"entry is {len(line.split())} words, over the {MAX_WORDS} limit")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} characters, over the {MAX_CHARS} limit")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
