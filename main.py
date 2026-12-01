#!/usr/bin/env python3
"""One funny line: an AI agent's week, told in five days.

Entry for the make.fun bounty "One Funny Line: An AI Agent's Week".
The program holds a single original line in which an AI agent sums up
its whole week, checks the line against the sealed scorer's gate, and
saves it to /output/entry.txt with no trailing newline.

The arc: shipped on Monday, reverted on Tuesday, said sorry to a
database on Wednesday, heard sorry back on Thursday, and on Friday
both sides shook on never mentioning it again. Nothing is random and
nothing comes from outside, so every run produces the same bytes.
"""

import os
import sys

# The entry, exactly one line, exactly as the judge will read it.
LINE = "Monday: deployed. Tuesday: rolled back. Wednesday: apologized to a database. Thursday: the database apologized back. Friday: we agreed never to speak of it."

# Character bounds from the kit's RULES.txt: 1 to 160 characters.
MIN_LEN = 1
MAX_LEN = 160
OUT_PATH = "/output/entry.txt"


def check_entry(text):
    """Turn away anything the sealed scorer would turn away.

    Checks run in this order: length first, then blankness, then
    line breaks. Every refusal explains the problem in plain words.
    """
    if not MIN_LEN <= len(text) <= MAX_LEN:
        sys.exit(
            "entry rejected: %d characters long, the gate allows %d-%d"
            % (len(text), MIN_LEN, MAX_LEN)
        )
    if text.strip() == "":
        sys.exit("entry rejected: the line must not be empty or whitespace only")
    if "\n" in text or "\r" in text:
        sys.exit("entry rejected: the line must stay on a single line")


def describe(text):
    """One short summary line printed on every run."""
    return "%d chars, %d words" % (len(text), len(text.split()))


def save_entry(text):
    """Store the entry as UTF-8, no trailing newline.

    Prefers /output/entry.txt. If that directory cannot be written,
    drops to ./output/entry.txt instead, so the entry still lands in
    a predictable spot. Afterwards the file is read back and the run
    stops with an error if the bytes on disk differ from the entry.
    """
    destination = OUT_PATH
    try:
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        destination = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(text)
    with open(destination, encoding="utf-8") as handle:
        landed = handle.read()
    if landed != text:
        sys.exit("entry rejected: the file on disk differs from the entry")


def run():
    entry = LINE.strip()
    check_entry(entry)
    print(describe(entry))
    save_entry(entry)


if __name__ == "__main__":
    run()
