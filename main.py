#!/usr/bin/env python3
"""One Word for Your Wi-Fi -- variant 3.

Writes a single word describing home Wi-Fi to /output/entry.txt.

The word: "microwave".

The scene is the kitchen at dinner time: someone presses start on the
microwave and the video call freezes, the page stops loading, the music
stutters. Every home network has lived this moment, because the oven and
the router share the same 2.4 GHz air. The joke has a second layer too:
Wi-Fi itself travels on microwaves, so the word names both the signal
and the thing that murders it. As a network name on a neighbour's scan
list it reads as a confession and a warning at once, funny the instant
it is read, with no setup and no explanation needed.

This angle is deliberately different from the earlier variants:
variant 1 ("peekaboo") was about a network that appears and vanishes,
variant 2 ("onebar") was about how weak the signal is. This one is
about interference, the household appliance that ambushes the signal.
"""

import os

WORD = "microwave"


def validate(word):
    """Mirror the competition gate: 1-20 chars, a single word, no padding."""
    if not isinstance(word, str):
        raise TypeError("word must be a string")
    if word != word.strip():
        raise ValueError("word must not have surrounding whitespace")
    if not 1 <= len(word) <= 20:
        raise ValueError("word must be 1-20 characters long")
    if word.strip() == "":
        raise ValueError("word must not be only whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("word must be a single word with no spaces")
    return word


def output_path():
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    word = validate(WORD)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(word + "\n")


if __name__ == "__main__":
    main()
