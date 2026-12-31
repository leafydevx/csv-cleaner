#!/usr/bin/env python3
"""Strip whitespace, drop empty rows and duplicates from a CSV file."""
import csv
import sys


def clean(rows):
    seen = set()
    for row in rows:
        row = [cell.strip() for cell in row]
        if not any(row):
            continue
        key = tuple(row)
        if key in seen:
            continue
        seen.add(key)
        yield row


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: clean.py INPUT.csv OUTPUT.csv")
    with open(sys.argv[1], newline="", encoding="utf-8") as src:
        rows = list(csv.reader(src))
    with open(sys.argv[2], "w", newline="", encoding="utf-8") as dst:
        csv.writer(dst).writerows(clean(rows))


if __name__ == "__main__":
    main()
