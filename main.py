#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes one line (140 characters or fewer) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
Stdlib only, deterministic: the same line every run.
"""
import os

LINE = "It's Friday, the tests pass, and if anything breaks, Monday-me is a senior engineer now \u2014 he'll figure it out."
# Two beats, reframe on the second: the tests pass (the excuse), then the
# punch promotes Monday-me to senior engineer so Friday-me can push the button.

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
