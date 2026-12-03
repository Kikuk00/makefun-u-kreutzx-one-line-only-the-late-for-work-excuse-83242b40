#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single funny late-for-work excuse line to entry.txt.

The line is a straight-faced excuse delivered to a manager at the office
door: the speaker stopped to help a stranger jump-start his car and ended
up as the stranger's getaway driver. One concrete detail (the jump-start),
one sharp twist (good Samaritan reverses into unwitting accomplice), no
traffic, no alarm clock, no flat tyre.

REVISION (editor pass): the first draft had the speaker's cat swallow the
car keys, with the vet saying they'd be passed by nine. That premise was
a familiar "pet ate my homework" trope and its payoff was the only
obvious next beat, so the laugh was telegraphed. The new line replaces
the premise entirely: the twist (helper becomes getaway driver) cannot
be seen coming from the setup, which is what the judge brief rewards
most after staying on subject.

Standard library only, deterministic, no network access.
"""

import os
import sys

# The excuse: original, written for this entry. 91 characters.
LINE = (
    "Sorry I'm late \u2014 I helped a stranger jump-start his car "
    "and ended up as his getaway driver."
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
        handle.write(LINE + "\n")

    # Verify what was actually written, not just what we intended.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        print("error: written output does not match the excuse", file=sys.stderr)
        return 1
    if not (1 <= len(written) <= MAX_CHARS) or not written.strip():
        print("error: written output failed validation", file=sys.stderr)
        return 1

    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
