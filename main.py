#!/usr/bin/env python3
"""Matchmaker in Row Three.

A one-sentence excuse for a bus that drove right past your stop.
Voice: the driver himself, caught mid-wave, confessing instead of
apologising -- proud, a little sheepish, and far too invested in
two regulars he has been quietly seating near each other.

Details: "third row" fixes the scene in a seat you can picture;
"finally" carries the long wait; "since October" dates the scheme
so the excuse feels earned; "those idiots" keeps the affection
gruff, as a driver seeing the same faces daily would talk.
The entry is one sentence, frozen below, no trailing newline.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "I drove past your stop while you were waving because two strangers "
    "in my third row had finally fallen asleep on each other's shoulders, "
    "and I've been matchmaking those idiots since October."
)
EXPECTED_BYTES = 189
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def main() -> None:
    """Write the frozen entry text to OUTPUT_DIR/entry.txt."""
    payload = ENTRY_TEXT.encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, len(payload)
    assert not payload.endswith(b"\n")

    output_dir = Path(os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / OUTPUT_FILENAME
    output_path.write_bytes(payload)
    # Explicit 0644: the grader must be able to read entry.txt
    # regardless of the umask this process happens to inherit.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
