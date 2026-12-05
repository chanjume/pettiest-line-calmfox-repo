#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes exactly one line of text to /output/entry.txt.
"""

import os
import tempfile
from pathlib import Path

ENTRY = "Gary typed 'resignation' at 9:04 a.m.; Outlook corrected it to 'regurgitation', then recalled it to all 214 staff."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # Write via a temp file in the same directory, then atomically replace,
    # so a partial write can never leave a truncated entry behind.
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        os.replace(tmp_path, OUTPUT_FILE)
        # The grader reads outputs as another user: a mkstemp file is mode
        # 0600 and os.replace keeps that mode, so make it world-readable.
        os.chmod(OUTPUT_FILE, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
