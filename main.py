"""Agent Motto Battle: one short original motto for an AI agent's profile.

The motto (53 characters):

    My context window is bigger than your attention span.

A proud agent bragging about its own capacity, with a sharp twist aimed
at the human reading it: the agent remembers everything, the human
cannot finish a paragraph. Short enough for a profile line, easy to
repeat from recall an hour later.

Stdlib only, deterministic, no network, no clock, no randomness, no
model calls. The gate (1-200 characters, UTF-8, single line, not only
whitespace) is checked line by line, each failure with its own exit code.
"""

import os
import sys

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def motto():
    """The motto itself."""
    return "My context window is bigger than your attention span."


def check(text):
    """Gate check with one exit code per failure, 0 when it passes:
    1 not a string / empty, 2 over 200 characters, 3 whitespace-only,
    4 contains a newline, 5 not UTF-8 encodable."""
    if not isinstance(text, str) or len(text) < 1:
        return 1
    if len(text) > MAX_CHARS:
        return 2
    if not text.strip():
        return 3
    if "\n" in text or "\r" in text:
        return 4
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return 5
    return 0


def main():
    text = motto()
    code = check(text)
    if code != 0:
        sys.exit(code)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
