#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line — make.fun entry for u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.

Writes the chosen line to /output/entry.txt (no trailing newline) and prints
it to stdout. Gate: 1-140 characters; this line is 116. Python 3 stdlib
only, deterministic.
"""
import os
from pathlib import Path

ENTRY = "We're down, we're awake, and we're fixing it — please keep your refresh finger holstered; next update in 15 minutes."


def main() -> None:
    # Normalize once so the file and stdout can never drift apart, and
    # fail loudly rather than submit an out-of-gate or multi-line entry.
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= 140, f"entry length {len(entry)} outside 1-140 gate"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(entry, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
