#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse (make.fun) — program/v1 entry.

Writes one single-sentence excuse for being late to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

EXCUSE = (
    "Sorry I'm late — my cat fell asleep on my shoes, "
    "and moving her felt like evicting a tiny landlord."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    # The grader reads the output as another user: file world-readable.
    # Never chmod the output directory itself.
    os.chmod(output_path, 0o644)
    # Self-check: the gate wants 1-160 characters of UTF-8, one sentence.
    # Read the file back and fail loudly rather than ship a truncated line.
    with open(output_path, "rb") as f:
        written = f.read()
    assert written == EXCUSE.encode("utf-8"), "entry.txt bytes differ"
    assert 1 <= len(EXCUSE) <= 160, "excuse outside the 1-160 character gate"
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1, "not one sentence"


if __name__ == "__main__":
    main()
