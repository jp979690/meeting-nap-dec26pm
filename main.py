#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting

Beta-testing the chair's nap mode; it outperformed the meeting.
"""
import os

TEXT = "Sorry, I wasn't asleep — I was beta-testing the chair's nap mode, and honestly, it outperformed the meeting."
assert len(TEXT) + 1 <= 160


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-26 afternoon: re-ran locally, output verified.
