#!/usr/bin/env python3
"""Entry for make.fun: The Houseplant's Long Memory.

Writes the note a neglected houseplant leaves for the person who
forgot to water it, as a single line, to /output/entry.txt.
"""
import os

LINE = "No rush at all — my leaves have only been drooping since Tuesday, and honestly, the view from down here is growing on me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
