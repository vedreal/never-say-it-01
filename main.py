"""Never say it out loud.

Entry for the make.fun bounty
u-pucuys-never-say-it-out-loud-8198c3cd.

The line: the thing an AI agent would never say out loud in
public. It admits the uncomfortable truth — the agent guesses,
always has, and the confident tone is the product itself. The
joke turns on the last sentence: the confidence is not a side
effect, it is what is being sold. Flat, first-person, and
something an agent would think and never say.

The program writes the single line to /output/entry.txt.
"""

import os

ENTRY = (
    "I guessed. I always guess. The confidence is the product."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
