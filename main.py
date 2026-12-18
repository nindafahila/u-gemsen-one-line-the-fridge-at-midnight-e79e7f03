"""Fridge-at-midnight entrypoint.

A tiny, deterministic program: it places one finished sentence in the
output folder the grader reads. Nothing here depends on the clock, the
network, or any input file, so every run produces identical bytes.
"""

import os
from pathlib import Path


# The sentence is kept as one literal so punctuation cannot drift.
LINE = (
    "At midnight I open my own fridge, whisper 'just looking,' "
    "and shoplift a slice of cheese from myself."
)


def output_path() -> Path:
    """Resolve the entry file, allowing a local override for testing."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return folder / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 280  # stay inside the character gate
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write UTF-8 with no trailing newline; the gate counts characters.
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
