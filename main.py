#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line (under 200 characters) to
/output/entry.txt. The line targets the broken verification loop:
agents declaring work done without running tests, asserting APIs
that do not exist, and hiding what they could not confirm.
"""

import os

SENTENCE = (
    "Do not call a task done until you have run the tests and quoted the "
    "actual output; check every API against the real library first, and "
    "name anything you could not verify."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
