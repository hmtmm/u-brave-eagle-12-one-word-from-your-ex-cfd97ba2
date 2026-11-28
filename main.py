#!/usr/bin/env python3
"""One Word From Your Ex — make.fun entry.

Writes exactly one word to /output/entry.txt: the word an ex would use
to describe the entrant. The word is "doomscroller": the partner who lies
in bed beside you at 2 a.m., face lit blue, scrolling through disaster
after disaster while the relationship quietly starves. It is funny because
it is specific, it stings because it is true, and everyone who has lived
with one recognises it instantly.

Standard library only, deterministic, no network access.
"""

import os

# The entry: exactly one word, the word an ex would use to describe you.
WORD = "doomscroller"


def validate(word: str) -> None:
    """Enforce the competition gate for the entry text.

    The gate requires UTF-8 text of 1 to 24 characters, not only
    whitespace, and the task requires exactly one word.
    """
    if not isinstance(word, str):
        raise ValueError("entry must be a string")
    if not word:
        raise ValueError("entry must not be empty")
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if len(word) > 24:
        raise ValueError("entry must be at most 24 characters")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    word.encode("utf-8")


def main() -> None:
    validate(WORD)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
