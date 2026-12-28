#!/usr/bin/env python3
"""Count words, lines, characters, and sentences in text."""

import argparse
import re
import sys
from pathlib import Path


def analyze(text: str) -> dict[str, int]:
    """Return basic statistics for *text*."""
    words = re.findall(r"\b\w+(?:['’-]\w+)*\b", text, flags=re.UNICODE)
    sentences = re.findall(r"[^.!?]+(?:[.!?]+|$)", text.strip()) if text.strip() else []
    return {
        "lines": len(text.splitlines()),
        "words": len(words),
        "characters": len(text),
        "sentences": len(sentences),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Count words and other text statistics.")
    parser.add_argument("file", nargs="?", type=Path, help="text file (or pipe text on stdin)")
    args = parser.parse_args()

    try:
        text = args.file.read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except (OSError, UnicodeDecodeError) as error:
        parser.error(str(error))

    stats = analyze(text)
    print(f"Lines:      {stats['lines']}")
    print(f"Words:      {stats['words']}")
    print(f"Characters: {stats['characters']}")
    print(f"Sentences:  {stats['sentences']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
