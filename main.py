#!/usr/bin/env python3
"""Write the contest entry sentence to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "I saw you waving, but my engine had just found that warm hum it only gets "
    "after four stops, so I chose the hum over you, and all I ask is that you see "
    "it from my side of the glass."
)

OUTPUT = Path("/output/entry.txt")
TERMINATORS = ".!?"


def validate(text: str) -> None:
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1-280"
    assert text.strip(), "sentence is only whitespace"
    assert text[-1] in TERMINATORS, "sentence must end with a terminator"
    assert text[-2] not in TERMINATORS, "sentence must end with exactly one terminator"
    assert not any(ch in TERMINATORS for ch in text[:-1]), (
        "sentence must not contain internal sentence-ending punctuation"
    )
    assert "\n" not in text, "sentence must be a single line"


def main() -> None:
    validate(SENTENCE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(f"wrote {OUTPUT} ({len(SENTENCE)} characters)")


if __name__ == "__main__":
    main()
