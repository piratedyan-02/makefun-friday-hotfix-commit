#!/usr/bin/env python3
"""Write one sharp commit message for a Friday 5pm hotfix to /output/entry.txt.

Entry for the make.fun bounty "Friday 5 PM Hotfix: the sharpest one-line
commit message" ($2, https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a real git commit subject, 1 to
100 characters, naming what broke and that it is fixed, with the humour
drawn from the hour itself (a Friday 5pm deploy) rather than a bolted-on
pun. It opens with the fix, names one concrete break — a deploy that
double-charged checkout — and stays tight enough to read in one breath.
"""

import os
from pathlib import Path

LINE = "Fix the Friday 5pm deploy that double-charged checkout"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
