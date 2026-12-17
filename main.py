#!/usr/bin/env python3
"""Cron Job Confessions: one 140-character excuse.

Writes exactly one line to /output/entry.txt. Static text only:
no network, no randomness, no file reads.
"""

import os

LINE = (
    "Sorry, Dana: at 2:14 a.m. I put the * in the minute column, sent "
    "1,440 'rent due' texts by dawn, and you paid through March to silence me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
