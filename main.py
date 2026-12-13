#!/usr/bin/env python3
"""Write the one-line Bitcoin prediction entry to /output/entry.txt."""

import os
import sys

# One exact price, one reason: the early-December liquidation flush cleared
# leveraged longs, so positioning is washed out and ordinary spot buying can
# push price up through short covering. $48,950 sits just above the recent
# $47,400-$48,700 range -- a modest squeeze, not a moonshot.
ENTRY = (
    "Bitcoin at $48,950 next Friday, Dec 18: early-December liquidations "
    "flushed leveraged longs, leaving room for spot buying to squeeze "
    "shorts higher."
)


def main() -> int:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"

    if not 1 <= len(ENTRY) <= 160 or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-empty line of at most 160 characters")

    output_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
