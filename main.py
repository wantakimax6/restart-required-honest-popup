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
reach the judge. The write itself is atomic (temporary file plus
rename) and is read back afterwards to prove the bytes on disk are
exactly the validated line.
"""

import os
import sys
import tempfile

MIN_CHARS = 1
MAX_CHARS = 199

LINE = (
    "Restart required to install updates. Your screen is shared, "
    "your boss is watching, and your 40 unsaved tabs are about to "
    "close in front of everyone. All for one new emoji you'll never use."
)


def validate(line: str) -> str | None:
    """Return an error message if `line` breaks the bounty gate."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        return (
            f"entry is {len(line)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if line != line.strip():
        return "entry must not start or end with whitespace"
    return None


def write_entry(line: str, out_path: str) -> None:
    """Write `line` atomically, then read it back to prove it landed."""
    out_dir = os.path.dirname(out_path)
    fd, tmp_path = tempfile.mkstemp(
        dir=out_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(line)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, out_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    with open(out_path, encoding="utf-8") as f:
        if f.read() != line:
            raise IOError("written entry does not match validated line")


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    try:
        write_entry(LINE, out_path)
    except OSError as exc:
        print(f"failed to write entry: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
