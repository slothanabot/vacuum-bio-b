#!/usr/bin/env python3
"""The Router Knew the Deadline — make.fun entry for
"The Funniest Deadline Excuse" (u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9).

Writes one line — the funniest excuse a human gives for missing a
deadline — to /output/entry.txt. Deterministic, no network, no secrets,
everything self-contained. The gate (RULES.txt) requires the file to be
UTF-8 text of 1 to 120 characters and not only white space; this program
self-verifies those limits before writing.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "My router died at 11:58, so I tethered off my neighbour's "
    "Wi-Fi \u2014 and he was the one who set the deadline."
)

MAX_CHARS = 120


def gate_ok(text: str) -> bool:
    """Mirror the house gate: UTF-8, 1-120 characters, not only whitespace."""
    if not text or text.strip() == "":
        return False
    if len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    text.encode("utf-8")  # raises if not encodable
    return True


def main() -> int:
    if not gate_ok(ENTRY):
        print("gate check FAILED: entry is not 1-120 chars / single line",
              file=sys.stderr)
        return 1

    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local runs without a writable /output fall back next to main.py.
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")

    print(f"wrote {out} ({len(ENTRY)} chars)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
