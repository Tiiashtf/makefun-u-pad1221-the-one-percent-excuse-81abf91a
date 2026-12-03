#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty u-pad1221-the-one-percent-excuse-81abf91a.

Writes exactly one line: the funniest excuse a laptop gives for dying
at one percent battery. Deterministic: the same line every run.
"""

import os

EXCUSE = "One percent left and I'm spending it on this sentence instead of your spreadsheet."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check, mirroring the sealed scorer: the line must be
    # UTF-8 text of 1 to 200 characters, not only white space, one line.
    line = EXCUSE
    assert line.strip(), "excuse must not be only white space"
    assert "\n" not in line, "excuse must be a single line"
    assert 1 <= len(line) <= 200, "excuse must be 1 to 200 characters"
    line.encode("utf-8")
    # Never delete the output directory itself: the grader may run us with
    # a root-owned /output inside a sticky parent. Only create it if missing.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
