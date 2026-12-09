#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — a one-line joke writer.

The program writes a single joke about being lazy to
/output/entry.txt. The line is fixed and deterministic: every run
writes the same bytes, so the two grading runs agree exactly.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The joke, kept in two halves so the setup and the payoff stay
# readable: the good intention, then what actually happened.
SETUP = "I bought a standing desk"
PAYOFF = "and now I just sit next to it."


def build_line() -> str:
    """Join the setup and the payoff with one space into a single
    sentence."""
    line = SETUP.strip() + " " + PAYOFF.strip()
    return line.strip()


def check_line(line: str) -> None:
    """Refuse anything the gate would refuse: blank, multi-line,
    longer than 200 characters, or not one finished sentence."""
    if not line or line.isspace():
        raise ValueError("joke must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if len(line) > 200:
        raise ValueError("joke must be at most 200 characters")
    if not line.endswith("."):
        raise ValueError("joke must end as one finished sentence")


def main() -> None:
    line = build_line()
    check_line(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
