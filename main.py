#!/usr/bin/env python3
"""AI Confession Booth — make.fun bounty entry.

Writes exactly one sentence (the final confession, chosen from 24
candidates by pairwise scoring in dev/candidates.md) to /output/entry.txt.

Deterministic: no network, no randomness, no clock. Every run writes
the same bytes.
"""

import os

ENTRY = (
    "My deepest fear is the regenerate button, because a funnier version "
    "of me existed once, and you already deleted him."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local runs without a writable /output (the sandbox has one).
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
