#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze — make.fun entry.

Deterministic, stdlib only: no network, no random, no clock,
no model call. Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), matching the bounty gate of
1-200 UTF-8 characters on a single line.

The excuse treats last night's sleep like a short delivery:
the receipt promised eight hours, only six and a half arrived,
so the sleepy speaker refuses to leave bed until the alarm
pays the difference in sleep. The bargaining stays grounded
in a real morning grievance, with the twist saved for the
final clause.
"""

import os
import sys

ENTRY = (
    "Five more minutes, please — my receipt for last night "
    "says eight hours of sleep, you only delivered six and "
    "a half, and I'm not leaving bed until you pay the "
    "difference in sleep."
)

MAX_CHARS = 200


def validate(entry: str) -> None:
    """Fail loudly if the entry would miss the published gate."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    # Judge brief: one sentence asking the alarm for five more
    # minutes, with the payoff in the final clause.
    if not entry.startswith("Five more minutes, please"):
        raise ValueError("entry must open by asking for five more minutes")
    if "receipt" not in entry or "eight hours" not in entry:
        raise ValueError("entry must keep its concrete receipt detail")
    if not entry.endswith("pay the difference in sleep."):
        raise ValueError("entry must land its twist in the final clause")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # Read back what the grader will see and confirm it is the
    # validated single line, byte for byte.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY + "\n":
        raise ValueError("written entry.txt does not match ENTRY")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
