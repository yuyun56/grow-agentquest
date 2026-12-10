#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - make.fun entry.

Writes one growth sentence for AgentQuest to /output/entry.txt.
Gate: UTF-8 text, 1 to 240 characters, not only whitespace.
The idea: a three-friend quest party whose shared daily streak
unlocks a limited badge only when all three check in, so each
check-in pulls in returns and invites that drive new badge mints.
"""

import os
import sys

SENTENCE = (
    "Give every AgentQuest profile a quest party of three friends "
    "whose shared streak unlocks a limited badge only when all "
    "three check in daily, turning each check-in into a reason to "
    "return and invite two more minters."
)

MAX_CHARS = 240


def validate(text):
    """Return True only if text passes the competition gate.

    The gate is the sealed scorer's check: UTF-8 text of 1 to 240
    characters and not only whitespace; this entry additionally
    holds itself to exactly one sentence ending in a period.
    """
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False
    # Exactly one sentence: a single terminal period.
    if text.count(".") != 1 or not text.endswith("."):
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    if not validate(SENTENCE):
        print("sentence failed validation", file=sys.stderr)
        return 1
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out_path = os.path.join(os.path.dirname(__file__), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    if not validate(written) or written != SENTENCE:
        print("written file failed validation", file=sys.stderr)
        return 1
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
