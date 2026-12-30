#!/usr/bin/env python3
"""Write the bus's one-sentence excuse for sailing past a waiting rider."""

import os

CLAUSES = [
    "Sorry I sailed past you mid-wave,",
    "but I was seven minutes behind schedule,",
    "watching my left mirror for the cyclist in my blind spot,",
    "getting my cord yanked twice by a lady who treats it like a doorbell,",
    "and running so hot my brakes needed a lie-down before committing.",
]


def main() -> None:
    sentence = " ".join(CLAUSES)
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as handle:
                handle.write(sentence + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
