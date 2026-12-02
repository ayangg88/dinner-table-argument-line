#!/usr/bin/env python3
"""Dinner-table argument line: the burger-with-cutlery verdict.

Builds one single-sentence, twenty-word argument line for the
u-hamsyh-the-dinner-table-argument-line-7ea9b9b1 bounty and writes it
to /output/entry.txt. Pure standard library, fully deterministic.
"""

from pathlib import Path

LINE = "A burger eaten with a knife and fork is not a burger, it is a salad that lost its way."

OUTPUT_PATH = Path("/output/entry.txt")


def build_line() -> str:
    """Return the single argument line, unchanged.

    Kept as one literal so the wording can never drift between runs.
    """
    return LINE


def check_line(text: str) -> None:
    """Enforce the bounty gates before anything is written out."""
    assert 1 <= len(text) <= 180, f"length {len(text)} outside 1-180"
    assert text.count(".") == 1 and text.endswith("."), "must be exactly one sentence"
    words = text.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} outside 1-25"
    assert text == text.strip(), "no leading or trailing whitespace allowed"


def main() -> None:
    text = build_line()
    check_line(text)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} chars, {len(text.split())} words to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
