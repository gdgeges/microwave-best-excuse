#!/usr/bin/env python3
"""The Microwave's Best Excuse - a make.fun program/v1 entry.

The program writes one line to /output/entry.txt: the excuse a
microwave gives when the food comes out cold but the plate has been
turning the whole time. The line is a fixed string, so two runs of
this program always produce exactly the same bytes.
"""

import os
from pathlib import Path

EXCUSE = (
    "I spun it 47 times so evenly that every side got an equal share "
    "of no heat whatsoever."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
