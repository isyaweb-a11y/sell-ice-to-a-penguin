#!/usr/bin/env python3
"""Sell Ice to a Penguin — writes the pitch to /output/entry.txt."""

import os

# The line is the whole entry: one pitch that sells ice to a penguin — the
# buyer has been standing on the product all along; the upgrade is the story.
ENTRY = "You've been standing on my product your whole life. Today I'm selling you the premium version — same ice, better story."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
