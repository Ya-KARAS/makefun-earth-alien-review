#!/usr/bin/env python3
"""Writes the entry sentence to /output/entry.txt."""

SENTENCE = "Five stars for Earth: the locals were lovely, though they queue for hours to pay rent on a planet that is mostly water they can't drink."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
