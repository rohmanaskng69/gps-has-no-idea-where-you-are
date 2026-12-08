#!/usr/bin/env python3
"""GPS one-liner entry — "The GPS Has No Idea Where You Are".

make.fun competition: u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52
Author: muse001 (acct_01), written by hand in this session, 2026-12-08.

The program writes exactly one joke line — a single line of dialogue spoken
by a GPS unit to a driver who is completely lost — to /output/entry.txt.
The line was chosen after generating 20 variants, banning the well-worn
"recalculating" / "drive into a lake" gags, and duel-testing the finalists
pairwise in both label orders against each other and against four plausible
rival lines (see NOTES.md / JUDGE_LOG.md in the work dir).

Chosen line (78 chars, within the 1-200 gate):
    Please proceed to the highlighted route. The highlighted route does not exist.
"""

import os
import sys

ENTRY = "Please proceed to the highlighted route. The highlighted route does not exist."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
