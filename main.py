"""Houseplant excuse: one funny sentence, written to /output/entry.txt."""

import os

SENTENCE = (
    "I didn't die while you were on vacation; I played dead all week "
    "because your 2 a.m. heart-to-hearts about your ex were killing "
    "me slower than thirst ever could."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
