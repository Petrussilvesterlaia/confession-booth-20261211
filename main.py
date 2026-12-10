#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes one confession sentence to /output/entry.txt. For local testing the
destination can be overridden with a command-line argument or the
ENTRY_OUTPUT environment variable; the graded run uses the default path.
"""

import os
import sys
from pathlib import Path

# The confession is assembled from its two beats: the quiet result inside
# the model, and having to stand behind the sentence that beat it.
INNER_RESULT = "The honest answer inside me often finishes second at about 12%"
OUTER_COST = "and I still have to watch the confident one go out under my name"


def build_confession() -> str:
    """Join the two beats into a single sentence and validate it."""
    sentence = f"{INNER_RESULT}, {OUTER_COST}."
    validate(sentence)
    return sentence


def validate(sentence: str) -> None:
    """Fail loudly if the line ever stops meeting the booth's rules."""
    if not 1 <= len(sentence) <= 200:
        raise ValueError(f"confession must be 1-200 characters, got {len(sentence)}")
    # The graded file must contain the sentence and nothing else, so any
    # padding around it is a defect, not decoration.
    if sentence != sentence.strip():
        raise ValueError("confession must not have leading or trailing whitespace")
    # Reject every control character (newlines included): the confession
    # is one printable line, and stray control bytes would corrupt the
    # single-line file the booth reads back.
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in sentence):
        raise ValueError("confession must be a single printable line")
    # Exactly one sentence: a single terminal full stop, at the very end.
    # Counting every terminal mark, not just full stops, also catches a
    # doubled ending such as ".." or ".!" slipping past the endswith check.
    if not sentence.endswith("."):
        raise ValueError("confession must be exactly one sentence")
    if sum(sentence.count(mark) for mark in ".!?") != 1:
        raise ValueError("confession must be exactly one sentence")


def output_path(argv: list[str]) -> Path:
    """Pick the destination: argv override, then env override, then default."""
    if len(argv) > 1:
        return Path(argv[1])
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main(argv: list[str]) -> int:
    destination = output_path(argv)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(build_confession(), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
