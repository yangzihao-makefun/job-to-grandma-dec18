#!/usr/bin/env python3
"""Explain a modern job to grandma.

Data analyst, translated into grandma's economy:
counting, gossip, and knowing who owes whom.
The spreadsheet is just the village ledger with
electricity, and the real job is telling the
bosses what everyone already suspected, with
charts to make it sound official.
"""

import os

LIMIT = 200  # gate cap for this bounty
EXPLANATION = (
    "I count what everyone bought, who owes whom, and then",
    "tell the bosses what the village already knew,",
    "but with charts.",
)


def text():
    line = " ".join(EXPLANATION)
    assert len(line) <= LIMIT
    assert len(line.split()) <= 25
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
