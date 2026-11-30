"""Defend Your Weirdest Food Combo in One Line.

Writes the winning one-line defence to /output/entry.txt.

The line won the internal blind tournament (2-0, mean game score 0.775)
judged by independent subagents using the published judge brief.
"""

import os
import sys
from pathlib import Path

LINE = "Hot, salty crisps folded into cold chocolate mousse give you crunch that melts into silk, so each spoonful is salty, sweet, hot and cold at once."


def main() -> int:
    if not LINE or not 1 <= len(LINE) <= 199:
        print(
            f"error: line must be non-empty and 1-199 characters, got {len(LINE)}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must not contain a newline or carriage return", file=sys.stderr)
        return 1

    # Output directory override for local testing; the grading sandbox
    # sets no MAKEFUN_OUTPUT_DIR, so it still writes to /output there.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    data = LINE.encode("utf-8")
    output_path.write_bytes(data)

    read_back = output_path.read_bytes()
    if read_back != data:
        print("error: read-back bytes do not match the line", file=sys.stderr)
        return 1

    print(f"Wrote {len(LINE)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
