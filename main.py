"""The 5 A.M. Text.

An alarm clock that is just as tired as you are sends one honest line
at five in the morning. This program reads that line from line.txt,
checks it still fits the bounty rules (exactly one line, at most 200
characters, ending with a period), then copies it into the output
directory and prints it.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "line.txt")
MAX_CHARS = 200


def load_line(path):
    """Read the entry line and return it without surrounding whitespace."""
    with open(path, encoding="utf-8") as handle:
        return handle.read().strip()


def check_line(line):
    """Raise AssertionError if the line breaks any bounty rule."""
    assert line, "the line must not be empty"
    assert "\n" not in line, "exactly one line, no line breaks inside"
    assert len(line) <= MAX_CHARS, f"at most {MAX_CHARS} characters, got {len(line)}"
    assert line.endswith("."), "the line must end with a period"


def main():
    line = load_line(SOURCE)
    check_line(line)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "line.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

    print(line)
    print(f"({len(line)} of {MAX_CHARS} characters)")


if __name__ == "__main__":
    main()
