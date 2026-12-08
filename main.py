#!/usr/bin/env python3
"""make.fun bounty entry: Prediction: Solana's Lowest Price in the Next 24 Hours.

Deterministic, standard-library-only. Writes the entry text to
/output/entry.txt and self-checks the make.fun gate (1-180 chars, non-blank).
"""

from pathlib import Path

ENTRY = (
    "Lowest $56.80 — SOL is down 18% in a week, the $58.66 support breaks, "
    "and sellers drag it toward the Dec 6 low of $56.49."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Validate before writing, so an invalid entry never lands in /output.
    if not ENTRY.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(f"entry length {len(ENTRY)} out of range 1-180")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write: a failed/interrupted write never leaves a partial entry.
    tmp_path = OUTPUT_PATH.with_suffix(".tmp")
    tmp_path.write_text(ENTRY, encoding="utf-8")
    tmp_path.replace(OUTPUT_PATH)

    # Self-check: 1-180 chars, non-blank (make.fun entry gate).
    text = OUTPUT_PATH.read_text(encoding="utf-8")
    assert text == ENTRY, "entry.txt does not match the expected entry text"
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of range 1-180"
    assert text.strip(), "entry is blank"

    print(
        f"Built entry ({len(text)} chars): {text!r} -> {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()
