#!/usr/bin/env python3
"""One-Line AI Roast: 140-Character Sprint - entry.

This is the entrypoint for make.fun's "One-Line AI Roast:
140-Character Sprint" bounty.

When run, it writes one line (124 characters): a one-line roast of
an AI assistant, to /output/entry.txt, the path the make.fun
program/v1 harness reads, and prints the same line to stdout.

The line itself must stay exactly as written in entry.txt.
"""
import os

# The entry line. Keep this exactly in sync with entry.txt.
LINE = "You're not a co-pilot. You're a backseat driver who learned to drive from the owner's manual and still needs a subscription."

OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Fail loudly if the line would miss the harness gate.

    The gate is one UTF-8 line of 1-140 characters, not only
    whitespace. Checking here means a careless future edit to LINE
    breaks the run instead of quietly producing an entry that is
    never judged.
    """
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry line is {len(line)} characters, gate is 1-140")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    if line != line.strip():
        raise ValueError("entry line must not have leading/trailing whitespace")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry line must round-trip as UTF-8")


def write_entry(path):
    """Write the entry line to path, creating its parent directory."""
    check_line(LINE)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    write_entry(OUTPUT_PATH)
    print(LINE)


if __name__ == "__main__":
    main()
