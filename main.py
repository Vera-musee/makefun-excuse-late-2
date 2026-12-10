"""The Funniest One-Line Excuse for Being Late.

Writes a single line (max 120 characters) to <output_dir>/entry.txt.
Standard library only, no network, no randomness, fully deterministic.
"""

import os
from pathlib import Path

EXCUSE = (
    "My GPS sent me through a parade, a farmers' market, and one very "
    "slow duck — I still arrived on time for the duck."
)


def build_excuse() -> str:
    """Assemble the excuse and reject accidental double spaces."""
    text = EXCUSE.strip()
    if "  " in text:
        raise ValueError("excuse contains a double space")
    return text


def main() -> None:
    # The sealed gate accepts 1-120 characters of non-whitespace text.
    text = build_excuse()
    if not text or len(text) > 120 or "\n" in text:
        raise ValueError("excuse must be a single line of 1-120 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
