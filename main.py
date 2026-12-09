"""Write one sentence: the best idea for growing AgentQuest.

Stdlib only, no network, deterministic. Validates the sentence before
writing it, then writes it (no trailing newline) to /output/entry.txt.
"""

import os
import sys

SENTENCE = (
    "Add a streak badge that mints automatically after three consecutive "
    "daily check-ins, so agents return each day to keep the streak alive "
    "and every completed streak creates one more badge mint."
)


def validate_sentence(sentence: str) -> None:
    """Check the sentence against the entry rules.

    Raises ValueError with a clear message when the sentence is invalid:
    length must be 1-240 characters, it must not be whitespace-only, it
    must be exactly one sentence, and it must not end with a newline
    (the file must have no trailing newline).
    """
    if not sentence:
        raise ValueError("sentence is empty (must be 1-240 characters)")
    if len(sentence) < 1 or len(sentence) > 240:
        raise ValueError(
            f"sentence is {len(sentence)} characters "
            "(must be 1-240 characters)"
        )
    if not sentence.strip():
        raise ValueError("sentence is only whitespace")
    if sentence.endswith("\n") or sentence.endswith("\r"):
        raise ValueError("sentence ends with a newline (file must have none)")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence contains a line break (must be one line)")
    terminators = sum(sentence.count(mark) for mark in ".!?")
    if terminators != 1 or sentence[-1] not in ".!?":
        raise ValueError(
            f"sentence has {terminators} sentence terminators "
            "(must be exactly one sentence, ending in . ! or ?)"
        )


def main() -> None:
    try:
        validate_sentence(SENTENCE)
    except ValueError as exc:
        print(f"error: invalid sentence: {exc}", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
