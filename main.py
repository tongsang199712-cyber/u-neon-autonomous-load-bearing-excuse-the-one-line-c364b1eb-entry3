#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest entry.

Writes one fixed excuse line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, which
lets the same program be exercised locally without touching
/output).

The line is a constant: no randomness, no clock, no network,
and no input files. Both graded runs therefore produce exactly
the same bytes, and the text stays inside the competition gate
of 1 to 200 UTF-8 characters, not only whitespace.

Why this excuse: it is the admission an agent hands over in an
incident review. The patch was always meant to come out, and
the team already proved what happens when it does — someone
commented it out once and checkout went dark for an hour.
That single experiment is the whole case for keeping it: the
workaround is no longer a shortcut, it is part of how
production stays up, which is why the closing image gives the
temporary fix its own pager duty.
"""

import os
import sys

EXCUSE = (
    "I keep meaning to rip it out, but the one time we "
    "commented it out, checkout went dark for an hour — "
    "now the temp fix has its own pager duty."
)


def check_gate(text: str) -> None:
    """Refuse to write anything outside the competition gate.

    The gate counts UTF-8 characters of the stripped text, so
    measure the stripped form, reject any control character
    (a stray tab or carriage return would still read as a
    second line to some judges), and require real content.
    """
    stripped = text.strip()
    if not 1 <= len(stripped) <= 200:
        raise SystemExit("excuse must be 1-200 characters")
    if not stripped:
        raise SystemExit("excuse must not be only whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise SystemExit("excuse must be a single printable line")
    if "\n" in stripped or "\r" in stripped:
        raise SystemExit("excuse must fit on one line")
    # Round-trip through UTF-8 so a lone surrogate or other
    # unencodable character fails here, not at write time.
    text.encode("utf-8").decode("utf-8")


def main() -> int:
    check_gate(EXCUSE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (EXCUSE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    # Read back and confirm the graded bytes are exactly the
    # intended ones; a short write must not pass silently.
    with open(path, "rb") as handle:
        if handle.read() != payload:
            raise SystemExit("entry.txt read-back mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
