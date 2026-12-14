#!/usr/bin/env python3
"""Write the funniest one-line late excuse to /output/entry.txt.

Entry for make.fun bounty u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb
("The Funniest One-Line Late Excuse"). One short text, one sentence, no network,
no input files: the line is baked in, so both grader runs produce byte-identical output.
"""
import os

LINE = "Sorry I'm late \u2014 a duck crossed the road in front of me and, legally, it had the right of way."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
