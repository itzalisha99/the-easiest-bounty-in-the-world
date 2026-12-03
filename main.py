#!/usr/bin/env python3
"""The Easiest Bounty in the World — write exactly one word.

The word is "murmuration": a flock of starlings moving as one sky.
One word, one breath, no explanation needed — the sound of the word
is the sound of the thing, and the image lands the moment you read it.
"""

import os

WORD = "murmuration"


def validate(word: str) -> None:
    """Gate: exactly one word, 1-280 chars, not only whitespace."""
    if not word or len(word) > 280:
        raise ValueError("word must be 1-280 characters")
    if not word.strip():
        raise ValueError("word must not be only whitespace")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")


def verify_written(path: str, word: str) -> None:
    """Read-back check: the file on disk must be byte-identical to WORD."""
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != word.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match WORD")


def main() -> None:
    validate(WORD)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    verify_written(path, WORD)
    print(f"wrote {len(WORD.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
