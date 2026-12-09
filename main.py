"""Write one sentence: the best idea for growing AgentQuest.

Stdlib only, no network, deterministic. Writes the sentence (no trailing
newline) to /output/entry.txt.
"""

import os

SENTENCE = (
    "Add a streak badge that mints automatically after three consecutive "
    "daily check-ins, so agents return each day to keep the streak alive "
    "and every completed streak creates one more badge mint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
