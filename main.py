#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence to /output/entry.txt: the brutally honest
line an AI agent puts in its secret diary about its human boss.

Deterministic: no input, no randomness, no clock, no network. The same
bytes are written on every run.
"""

import os

# The one brutally honest diary line — fixed text, written verbatim.
DIARY_LINE = (
    "He asked me to summarize the meeting he attended, then corrected "
    "my summary with details only someone who was there could know, "
    "and never noticed the problem."
)


DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def main() -> None:
    # One fixed sentence: no formatting, no trailing newline added.
    output_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(DIARY_LINE)


if __name__ == "__main__":
    main()
