#!/usr/bin/env python3
"""Write a one-line Yelp review from a pack of instant noodles."""

import os

LINE = (
    "★★☆☆☆ Boiled at 2:07am into yesterday's mug — third packet "
    "this week, eaten over Tuesday's deadline. I was ready in "
    "3 minutes; he's been 'starting tomorrow' since March."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
