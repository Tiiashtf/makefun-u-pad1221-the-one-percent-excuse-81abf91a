#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty u-pad1221-the-one-percent-excuse-81abf91a.

Writes exactly one line: the funniest excuse a laptop gives for dying
at one percent battery. Deterministic: the same line every run.
"""

import os

EXCUSE = "One percent left and I'm spending it on this sentence instead of your spreadsheet."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Never delete the output directory itself: the grader may run us with
    # a root-owned /output inside a sticky parent. Only create it if missing.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
