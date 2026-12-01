#!/usr/bin/env python3
"""Write the housecat's one-line apology to /output/entry.txt.

One single sentence, from the cat's point of view: a shameless,
unapologetic apology for knocking a full cup of coffee onto a
keyboard. The cat takes no blame — the mug was squatting in its
sunspot, so gravity did the rest.
Standard library only. Deterministic: the same fixed line every run.
"""

import os
import sys

LINE = (
    "Forgive me for baptising your keyboard in coffee, but the mug was "
    "squatting in my sunspot and my paw merely introduced it to gravity."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
