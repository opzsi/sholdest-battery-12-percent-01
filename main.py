#!/usr/bin/env python3
"""Write the one-line entry for Battery at 12 Percent.

Stdlib only, deterministic, no network, no env reads.
Writes the battery's excuse to /output/entry.txt.
"""

import os


ENTRY = (
    "I did not die at 12 percent, I retired early after you "
    "opened 47 tabs and called it research."
)


def main():
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
