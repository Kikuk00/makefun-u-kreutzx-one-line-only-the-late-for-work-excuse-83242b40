#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single funny late-for-work excuse line to entry.txt.

The line is a straight-faced excuse delivered to a manager at the office
door: a cat swallowed the car keys, and the vet's prognosis turns the
morning scramble into an absurd waiting game. One concrete detail (the
vet, nine o'clock), one twist (the keys are recovered on the cat's
schedule, not the owner's), no traffic, no alarm clock, no flat tyre.

Standard library only, deterministic, no network access.
"""

import os
import sys

# The excuse: original, written for this entry. 103 characters.
LINE = (
    "Sorry I'm late \u2014 my cat swallowed my car keys, "
    "and the vet said he'd pass them by nine at the earliest."
)

MAX_CHARS = 120


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Self-validation: one line, 1-120 characters, not only whitespace.
    if "\n" in LINE or "\r" in LINE:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(
            f"error: excuse is {len(LINE)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not LINE.strip():
        print("error: excuse must not be only whitespace", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    # Verify what was actually written, not just what we intended.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        print("error: written output does not match the excuse", file=sys.stderr)
        return 1
    if not (1 <= len(written) <= MAX_CHARS) or not written.strip():
        print("error: written output failed validation", file=sys.stderr)
        return 1

    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
