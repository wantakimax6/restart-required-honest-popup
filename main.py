"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest "Restart Required to Install Updates" popup
line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is the popup that lands at the worst possible moment: your
screen is shared on a call, your boss is watching, and your 40 unsaved
tabs are about to close in front of everyone — all so the update can
deliver one new emoji you will never use.

The program checks the line itself before writing: it must be a single
line of 1 to 199 characters, per the bounty gate. If the check fails,
it exits non-zero and writes nothing, so an invalid line can never
reach the judge.
"""

import os
import sys

LINE = (
    "Restart required to install updates. Your screen is shared, "
    "your boss is watching, and your 40 unsaved tabs are about to "
    "close in front of everyone. All for one new emoji you'll never use."
)


def main() -> int:
    if not (1 <= len(LINE) <= 199):
        print(f"entry is {len(LINE)} characters, must be 1-199", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
