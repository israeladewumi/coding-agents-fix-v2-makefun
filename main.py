"""Entry builder: One Sentence That Fixes Coding Agents (challenger v2).

Writes the one-sentence entry to /output/entry.txt, or to an
override directory for local testing (OUTPUT_DIR env var or argv[1]).
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "No library call without reading its installed signature; "
    "no done without running the test that would fail if you were wrong "
    "and pasting its output."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if len(text) < 1:
        raise ValueError("entry must be at least 1 character")
    if not text.endswith("."):
        raise ValueError("entry must end with a terminal period")
    if text.count(".") != 1:
        raise ValueError("entry must be one sentence: single terminal period")
    if any(mark in text for mark in ("!", "?", "\n")):
        raise ValueError("entry must be a single sentence on one line")
    # Semicolons are allowed: they join the two trigger-action pairs
    # without starting a second sentence.


def main() -> int:
    validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR") or (sys.argv[1] if len(sys.argv) > 1 else "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write exactly the entry text (no trailing newline) so repeated
    # runs are byte-identical.
    target.write_bytes(ENTRY.encode("utf-8"))
    print(f"wrote {target} ({len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
