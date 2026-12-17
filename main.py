#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single line - the funniest excuse for being late to work -
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

EXCUSE = "Sorry I'm late \u2014 my bed filed a formal complaint about me leaving it, and HR is still reviewing it."


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
