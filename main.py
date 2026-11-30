#!/usr/bin/env python3
"""Writes the funniest deadline excuse entry to /output/entry.txt.

make.fun competition: The Funniest Deadline Excuse
(u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9).
Deterministic, stdlib only, no network, reads no other file.
"""

import os

TEXT = "My laptop died mid-save, and the charger is in my other bag, which is in my car, which is at the mechanic's."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave it world-readable.
    # NOTE: never chmod /output itself — the grader mounts it root-owned and
    # chmod on it raises EPERM, failing the run. Only chmod the file we own.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
