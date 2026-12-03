"""Wallet Horoscopes for Next Week — one-line horoscope entry.

The entry is a single horoscope line for a crypto wallet, assembled
from its three spoken segments and checked against the competition
gate (at most 20 words, 1-140 characters) before it is emitted.

The program prints the line to stdout and writes the same bytes to
/output/entry.txt, the path the grader reads. Pure standard library
only: no third-party packages, no network.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The horoscope, in the order it is spoken. Joining the segments with
# single spaces reproduces the entry line exactly.
SEGMENTS = (
    "Next week your wallet finds love:",
    "a stablecoin, steady, faithful,",
    "and worth exactly one dollar forever.",
)

MAX_WORDS = 20
MAX_CHARS = 140


def build_entry():
    """Assemble the entry line from its segments."""
    return " ".join(SEGMENTS)


def validate(line):
    """Enforce the competition gate: one line, <=20 words, 1-140 chars."""
    words = line.split()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-140 characters, got %d" % len(line))
    if len(words) > MAX_WORDS:
        raise ValueError("entry must be at most 20 words, got %d" % len(words))
    if "\n" in line:
        raise ValueError("entry must be a single line")


def emit(line):
    """Print the line and write it to the grader's output path."""
    print(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


def main():
    line = build_entry()
    validate(line)
    emit(line)


if __name__ == "__main__":
    main()
