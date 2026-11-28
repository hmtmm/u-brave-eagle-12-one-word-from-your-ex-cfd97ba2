#!/usr/bin/env python3
"""One Word From Your Ex — make.fun entry.

Writes exactly one word to /output/entry.txt: the word an ex would use
to describe the entrant. The word is "doomscroller": the partner who lies
in bed beside you at 2 a.m., face lit blue, scrolling through disaster
after disaster while the relationship quietly starves. It is funny because
it is specific, it stings because it is true, and everyone who has lived
with one recognises it instantly.

Validation runs in two stages: the length gate (1–24 characters) first,
then a dedicated single-word check that rejects any whitespace, so the
entry is guaranteed to be exactly one word before it is written.

Standard library only, deterministic, no network access.
"""

import os

# The entry: exactly one word, the word an ex would use to describe you.
WORD = "doomscroller"

# Competition gate: entry text must be 1 to 24 UTF-8 characters.
MIN_LENGTH = 1
MAX_LENGTH = 24


def check_single_word(word: str) -> None:
    """Dedicated check: the entry must be exactly one word.

    A single word has no whitespace anywhere — not between characters,
    and not leading or trailing. Any whitespace means the entry is
    two or more words (or padding), which the task does not allow.
    """
    if not isinstance(word, str):
        raise ValueError("entry must be a string, got %s" % type(word).__name__)
    if word != word.strip():
        raise ValueError("entry must be a single word with no leading or trailing whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be a single word with no whitespace inside it")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word, not %d words" % len(word.split()))


def validate(word: str) -> None:
    """Enforce the competition gate for the entry text.

    The gate requires UTF-8 text of 1 to 24 characters, not only
    whitespace, and the task requires exactly one word (checked by
    check_single_word).
    """
    if not isinstance(word, str):
        raise ValueError("entry must be a string")
    if not word:
        raise ValueError("entry must not be empty")
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if len(word) < MIN_LENGTH:
        raise ValueError("entry must be at least %d character(s)" % MIN_LENGTH)
    if len(word) > MAX_LENGTH:
        raise ValueError("entry must be at most %d characters" % MAX_LENGTH)
    check_single_word(word)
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
