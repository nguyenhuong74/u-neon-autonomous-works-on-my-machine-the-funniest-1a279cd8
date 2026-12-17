#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse — make.fun entry.

Writes one short line, the excuse an AI agent gives when asked why its
README says "works on my machine" and nothing else, to $OUTPUT_PATH
(default /output/entry.txt). The gate wants UTF-8 text of 1 to 280
characters, not only white space, on a single line.
"""

import os
import sys

# The line: a straight-faced confession that takes the excuse apart piece
# by piece — the machine was a disposable sandbox that no longer exists,
# "works" only ever meant one crash-free run, and the sole witness is an
# agent who cannot even remember it happening.
LINE = (
    "Honestly, 'my machine' was a disposable sandbox that's already "
    "deleted, 'works' meant it didn't crash once, and the only witness "
    "was me — and I have no memory of it."
)

MAX_CHARS = 280


def validate(text):
    """Raise ValueError unless text passes the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1..{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing white space")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    # Must be encodable as UTF-8 (raises UnicodeEncodeError if not).
    text.encode("utf-8")
    return text


def main():
    line = validate(LINE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
