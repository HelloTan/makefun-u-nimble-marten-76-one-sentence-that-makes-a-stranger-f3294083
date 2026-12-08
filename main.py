#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes the entry sentence to /output/entry.txt.
Deterministic: the same sentence on every run, byte for byte.
"""

import os
from pathlib import Path

SENTENCE = (
    "You look like someone whose plants survive, whose jokes land, "
    "and whose worst days still end with dessert \u2014 keep going, "
    "stranger, the world is quietly better with you in it."
)


MAX_CHARS = 280


def validate(sentence: str) -> None:
    """Enforce the competition gate before writing: 1-280 chars, one sentence."""
    text = sentence.strip()
    if not text:
        raise ValueError("entry sentence is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry sentence is {len(text)} chars, over {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "http://" in text or "https://" in text:
        raise ValueError("entry must not contain a link")


def main() -> None:
    validate(SENTENCE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
