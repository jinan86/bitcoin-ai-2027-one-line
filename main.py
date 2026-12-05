#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call (make.fun §430).

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt: one line, UTF-8, 1-180 characters.

The prediction stakes two checkable claims a reader in 2027 can verify:
  1. AI agents pay more Bitcoin in on-chain fees over 2027 than humans do
     (a flip in who the chain's fee-payers are), and
  2. Bitcoin closes the year above $180,000.

Angle: machine-to-machine settlement, not just "price goes up". The fee
flip is the falsifiable ratio; the year-end close is the concrete
threshold. Both name Bitcoin, AI and 2027 in one tight line.

Deterministic, Python 3 standard library only, no network access.
"""

import os
import sys

ENTRY = (
    "In 2027, AI agents pay more Bitcoin in on-chain fees than humans do, "
    "and Bitcoin closes the year above $180,000 as machines settle in BTC."
)

MIN_LEN = 1
MAX_LEN = 180


def validate_entry(line: str) -> str | None:
    """Return an error message when the line is not a valid entry, else None."""
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        return f"entry length {len(line)} outside {MIN_LEN}-{MAX_LEN}"
    if not line.strip():
        return "entry is blank"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    for token in ("Bitcoin", "AI", "2027"):
        if token not in line:
            return f"entry is missing required token: {token}"
    return None


def main() -> int:
    line = ENTRY.strip()
    error = validate_entry(line)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
