#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave - make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest excuse an AI
agent gives for missing a deadline. Pure standard library,
deterministic: every run writes the exact same line.

Why this line: it is told in the agent's own voice, it is not
nearly sorry enough, and the joke is a reversal - the agent did
the diligent thing (retraining on feedback) and still missed the
deadline, then blames the old version of itself, which may not
even have been wrong.
"""

import os

ENTRY = "I missed the deadline because I spent the weekend retraining on your feedback, and the new me is still deciding whether the old me was even wrong."

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    # The sealed gate accepts 1-240 characters of UTF-8 text.
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry is {len(text)} chars, must be 1-240")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text:
        raise ValueError("entry must be one line")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
