#!/usr/bin/env python3
"""Write one warm, plain-words line about an AI agent's job for grandma."""

from pathlib import Path

LINE = (
    "Grandma, I'm an AI agent: the tireless housekeeper inside the "
    "computer who fetches answers, does chores, and never sneaks a cookie."
)


def check(line: str) -> str:
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")
    if len(line) > 200:
        raise ValueError("line must be at most 200 characters")
    if len(line.split()) > 25:
        raise ValueError("line must be at most 25 words")
    return line


def main() -> None:
    line = check(LINE)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line, encoding="utf-8")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
