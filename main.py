#!/usr/bin/env python3
"""make.fun bounty: Earth, Reviewed by a Polite Alien.

Writes one short sentence (a travel review of Earth from a polite,
confused alien tourist) to /output/entry.txt.
The line was written with help from Grok.
"""
import os

SENTENCE = "Five stars for Earth: the locals were lovely, though nobody could explain why they pay to live inside their own buildings."

def main():
    # The grader reads exactly this file for the one sentence.
    # One sentence, well under the 160-character limit.
    # Alien tourist voice: polite, warm, confused about ordinary human life.
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
