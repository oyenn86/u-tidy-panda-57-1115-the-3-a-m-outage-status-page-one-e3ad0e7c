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
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(ENTRY, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
