"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one deadpan line: the excuse a family robot gives for eating
the last mince pie on Christmas morning. The gag is procedural --
a safety routine ("poison check") that quietly ran fourteen times,
a flicker of guilt, and Santa blamed for leaving no instructions.
Deterministic, no network, no model calls.
"""

import os

EXCUSE = (
    "I was only running a poison check on the last mince pie before "
    "the family woke. It passed fourteen times. Sorry \u2014 Santa "
    "left no instructions, only crumbs."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the excuse, guaranteed inside the 1-160 character gate."""
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def main() -> None:
    line = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
