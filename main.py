#!/usr/bin/env python3
"""One-sentence excuse from a houseplant that played dead."""

import os

EXCUSE = (
    "I faked my death during your holiday because you confessed your "
    "love life to me every night at 2am, and as a plant, wilting was "
    "the only polite way to hang up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
