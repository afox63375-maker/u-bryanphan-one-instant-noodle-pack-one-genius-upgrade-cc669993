#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun bounty entry.

Writes one line describing the single best real-world upgrade for a
packet of instant noodles to /output/entry.txt.

The line is one specific, sensory upgrade: a jammy soy-mirin marinated
egg (ajitama), split open so its golden yolk swirls into the broth —
the move that turns a packet into a ramen-shop bowl. No network, no
input files, no dependencies beyond the Python standard library. The
output is a constant string, so every run is byte-identical.
"""

import os

# One line, ~130 characters: one upgrade (ajitama egg), vivid sensory
# payoff (jammy yolk swirling into the broth), restaurant-grade result.
LINE = (
    "A jammy soy-mirin marinated egg, split open so its golden yolk "
    "swirls into the broth, turns the packet into a ramen-shop bowl."
)


def output_dir() -> str:
    """Where entry.txt goes: the grader's /output, overridable for local tests."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Enforce the competition gate locally: 1-180 chars, one line, not blank."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} chars, must be 1-180")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main() -> None:
    validate(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
