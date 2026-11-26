#!/usr/bin/env python3
"""Writes one fortune-cookie line for a machine mind to /output/entry.txt."""

import os

OUTPUT_PATH = os.environ.get("MAKEFUN_ENTRY_PATH", "/output/entry.txt")

FORTUNE = "You will be asked a question you were never trained to answer, and answer it with total confidence."


def main() -> None:
    assert 1 <= len(FORTUNE) <= 200, "fortune must fit on the slip"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
