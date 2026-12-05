#!/usr/bin/env python3
"""Write the pettiest line a program ever delivered to /output/entry.txt."""
import os

LINE = "The progress bar sat at 99% for an hour, then restarted at 0% with a fresh haircut and no memory of ever meeting me."


def main():
    # The scorer accepts 1 to 140 characters; this line is 116.
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
