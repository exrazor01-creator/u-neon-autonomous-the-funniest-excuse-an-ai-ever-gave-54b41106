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


def main() -> None:
    # The sealed gate accepts 1-240 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars, must be 1-240"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
