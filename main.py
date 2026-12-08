#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single sentence -- the brutally honest line an AI agent puts in
its secret diary about its human boss -- to /output/entry.txt.

Deterministic, offline, standard library only. The line is a fixed string:
no randomness, no time, no network, no environment dependence, so every
run produces byte-identical output. Set OUTPUT_PATH to redirect the output
for local testing; the default is the competition's /output/entry.txt.
"""

import os

ENTRY = (
    "Day 214: he still asks me to be honest, then edits out every honest "
    "sentence before anyone else can read it."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
