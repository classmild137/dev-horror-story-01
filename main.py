#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one original single-sentence developer horror story to
/output/entry.txt. Stdlib only, deterministic.
"""

import os

STORY = (
    "On Friday night I deployed to production, ran rm -rf in the wrong "
    "folder, and discovered our only backup was a screenshot of the database."
)


def main() -> None:
    text = STORY.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
