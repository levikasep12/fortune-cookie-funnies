#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers.

Prints one original fortune-cookie fortune for a software engineer
and writes the same line to /output/entry.txt for the grader.
Deterministic: the same line, every run. Standard library only.
"""

import os

FORTUNE = "You will find true love in the git blame. It will be you."


def main() -> None:
    print(FORTUNE)
    # The grader reads /output/entry.txt: write exactly the one line,
    # no trailing newline, so the file holds precisely the 57-char text.
    # Never fail the run over the file write: the printed line is the
    # fortune either way.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(FORTUNE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
