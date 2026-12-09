#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt, the path the make.fun gate checks.
Pure Python standard library; deterministic output.
"""

# Writes the one-sentence debugging rule to /output/entry.txt.
import os

# The rule: reproduce the bug before changing a line.
RULE = (
    "Before you change a line, make the bug fail on demand \u2014 "
    "a bug you can't reproduce is a bug you can't prove you fixed."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
