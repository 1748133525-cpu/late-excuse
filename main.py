#!/usr/bin/env python3
"""Write a funny one-sentence excuse for being late to work."""

from pathlib import Path

SENTENCE = (
    "My bed filed for custody, my blanket made the case, "
    "and my pillow ruled against me."
)


def main() -> None:
    # Guard the bounty limits before writing anything.
    assert len(SENTENCE.split()) <= 18, "sentence exceeds 18 words"
    assert len(SENTENCE) <= 160, "sentence exceeds 160 characters"
    assert "\n" not in SENTENCE, "sentence must be a single line"

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
