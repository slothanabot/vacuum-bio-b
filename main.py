#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry (program/v1).

Writes one dating-app bio, in the robot vacuum's own voice, to
/output/entry.txt. Deterministic, self-contained, no network, no secrets.

The vacuum is bad at commitment: it bumps into walls, gets stuck under
the couch, and ghosts mid-date when its battery dies.

Revision pass: gate checks are now a standalone validate_entry() so the
scorer-visible rules are testable in isolation, the output write is
verified by reading the file back, and the output-directory creation
no longer crashes when ENTRY_OUTPUT has no directory component
(os.path.dirname returns "" for a bare filename).
"""

import os
import sys

ENTRY = (
    "I'll bump into your walls, get stuck under your couch, and ghost "
    "you mid-date \u2014 my battery dies before my commitment issues do."
)

MAX_CHARS = 160
MIN_CHARS = 1


def validate_entry(text: str) -> bytes:
    """Check the bio against the 1-160 char gate; return its UTF-8 bytes.

    Raises ValueError with a human-readable reason on any failure so the
    caller can report exactly which gate rule broke.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    try:
        return text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc


def main() -> int:
    try:
        data = validate_entry(ENTRY)
    except ValueError as exc:
        print(f"gate failed: {exc}", file=sys.stderr)
        return 1

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path) or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as fh:
        fh.write(data)
    # Read back and confirm the file on disk is exactly what we validated.
    with open(out_path, "rb") as fh:
        if fh.read() != data:
            print(f"gate failed: {out_path} does not match validated entry",
                  file=sys.stderr)
            return 1
    print(f"wrote {len(data)} bytes ({len(ENTRY)} chars) to {out_path}")
    print(f"gate check: OK ({MIN_CHARS}..{MAX_CHARS} chars, non-blank UTF-8)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
