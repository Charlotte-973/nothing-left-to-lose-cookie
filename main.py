#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny line (at most 120 characters): an excuse for eating
the last Christmas cookie. Deterministic, standard library only.
"""

import os

# Revised after duelling 15 candidate lines against the judge brief:
# the colon gives the excuse a spoken, shrug-and-confess timing, and
# dropping "checked/found" puts the punchline ("nothing left to lose")
# sooner with nothing spare after it.
LINE = "I saw my name on the naughty list and thought: well, nothing left to lose now."

assert 1 <= len(LINE) <= 120, "line must fit the 120-character gate"


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
