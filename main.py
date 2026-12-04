#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun entry.

Writes exactly one funny one-liner to /output/entry.txt.
Deterministic: the same line every run, no randomness, no network.
"""

import os

LINE = (
    "I asked an AI to write me a one-liner, so if this doesn't land, "
    "blame the robot — it already blamed me."
)


def output_path() -> str:
    """Where the grader expects the entry line."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
