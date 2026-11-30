#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry (program/v1).

Writes one dating-app bio, in the robot vacuum's own voice, to
/output/entry.txt. Deterministic, self-contained, no network, no secrets.

The vacuum is bad at commitment: it bumps into walls, gets stuck under
the couch, and ghosts mid-date when its battery dies.
"""

import os
import sys

ENTRY = (
    "I'll bump into your walls, get stuck under your couch, and ghost "
    "you mid-date \u2014 my battery dies before my commitment issues do."
)

MAX_CHARS = 160


def main() -> int:
    # Self-verify the gate limits before writing anything.
    text = ENTRY
    if not text or not text.strip():
        print("gate failed: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"gate failed: entry is {len(text)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    # Must be valid UTF-8 (it is a str, but encode to prove it).
    try:
        data = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"gate failed: entry is not UTF-8: {exc}", file=sys.stderr)
        return 1

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "wb") as fh:
        fh.write(data)
    print(f"wrote {len(data)} bytes ({len(text)} chars) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
