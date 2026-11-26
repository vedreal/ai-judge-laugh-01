"""The printer reads first.

Entry for the make.fun bounty
u-alfasurya91-make-the-ai-judge-laugh-6ed40225.

The joke: an office-life one-liner about the printer. Every
office worker has watched the printer jam at the worst possible
moment, and only on the document marked urgent. The turn is
that the printer must be reading the documents first — that is
how it knows which one to jam. The observation is true before
it is funny, the last word lands the surprise, and the whole
thing reads cleanly aloud in one line.

The program writes the single joke to /output/entry.txt.
"""

import os

ENTRY = (
    "The printer only jams on documents marked urgent, "
    "which is how I know it reads them first."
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
