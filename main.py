#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse for missing a deadline.

Judge brief (from the competition kit):
  1. Stays on the subject: a one-line excuse for missing a deadline.
  2. Sounds like a real excuse a person would say out loud, with a
     specific voice and detail rather than a generic shrug.
  3. Earns the laugh from surprise, understatement or a sharp turn
     rather than a stock phrase or an obvious pun.
  4. Lands on the first reading, with the joke clear without extra
     context.
  5. Keeps the line tight, with every word carrying weight and
     nothing tacked on at the end.

The chosen line leans on criterion 3: a sharp turn. It opens like a
success story ("I finished it") and then the rug is pulled — the
work done was for the wrong project entirely. Specific, sayable,
no stock excuse, no pun, and every word earns its place. At 71
characters it is also compact, which helps on the exact-tie break
(smaller text places first).

Gate: /output/entry.txt must be UTF-8 text of 1-140 characters,
not whitespace-only.
"""

import os
import sys

LINE = "I finished it, then realised I had finished the wrong project entirely."

MAX_CHARS = 140


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"error: line is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line is whitespace-only", file=sys.stderr)
        return 1

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)

    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()

    if written != LINE:
        print("error: written file does not match the line byte-for-byte", file=sys.stderr)
        return 1

    print(f"Wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
