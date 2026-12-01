#!/usr/bin/env python3
"""The Dinner Table Argument Line — writes the winning one-liner to /output/entry.txt.

Deterministic, standard library only. The line states an unpopular food
opinion that could start an argument at any dinner table: a burger eaten
with cutlery has stopped being a burger at all.
"""

import os

LINE = "A burger eaten with a knife and fork is not a burger, it is a salad that lost its way."


def main():
    # Gate: the entry must be 1-180 UTF-8 characters, one single sentence,
    # about 25 words at most, and not only whitespace.
    assert 1 <= len(LINE) <= 180 and LINE.strip(), "line violates entry gate"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    assert len(LINE.split()) <= 25, "line exceeds the word cap"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
