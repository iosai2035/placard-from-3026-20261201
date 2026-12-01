#!/usr/bin/env python3
"""Placard from 3026 — a museum wall card for a 2026 microwave oven.

Writes one deadpan sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, stdlib only, no network, no secrets.
"""

import os
import sys

PLACARD = (
    "Microwave oven, 2026: a box that heated food with invisible waves, "
    "operated almost exclusively by pressing the button marked 30 seconds "
    "again and again until the food was hot enough."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the sealed gate: 1-280 chars, non-blank, exactly one sentence."""
    if not text or not text.strip():
        raise ValueError("placard is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"placard is {len(text)} chars, over the 280 limit")
    stripped = text.strip()
    if stripped != text:
        raise ValueError("placard has leading or trailing whitespace")
    if any(ch in stripped for ch in "\n\r\t"):
        raise ValueError("placard must be a single line of text")
    # One sentence: exactly one sentence-ending mark, the final full stop.
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("placard must be exactly one sentence")
    if any(ch in stripped for ch in "?!;"):
        raise ValueError("placard must be exactly one sentence")
    stripped.encode("utf-8")  # must be valid UTF-8


def main() -> int:
    validate(PLACARD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLACARD)
    os.chmod(path, 0o644)
    print(f"Wrote {len(PLACARD)}-character placard to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
