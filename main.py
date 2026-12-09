#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse line to /output/entry.txt.

The line is a single sentence, specific and sayable out loud: a finished
report ruined by an autocorrect mishap. Deterministic: every run writes
the exact same bytes.
"""

import os
import sys

EXCUSE = (
    "I finished the report on time, but my laptop "
    "autocorrected it into a grocery list."
)


def main() -> int:
    # Gate: /output/entry.txt must be 1-140 characters. Fail loudly here
    # rather than shipping an invalid entry.
    if not 1 <= len(EXCUSE) <= 140:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, must be 1-140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
