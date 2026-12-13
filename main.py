"""One line to your boss you would never send, for make.fun.

The joke: one specific Friday-evening moment, the renamed
final file, and the meeting that should have been an email.
"""

import os

MESSAGE = (
    "Per your 6 p.m. Friday 'quick question': the file was "
    "final_v7_REAL, the meeting was an email, and my weekend "
    "just resigned."
)
MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"


def build_boss_line():
    """Return the unsent message exactly as drafted."""
    return MESSAGE


def flatten_spaces(text):
    """Return the text with every run of whitespace as one space."""
    return " ".join(text.split())


def check_boss_line(line):
    """Reject an empty or over-long unsent message."""
    cleaned = flatten_spaces(line)
    if not cleaned:
        raise ValueError("the unsent message is blank")
    if len(cleaned) > MAX_CHARS:
        raise ValueError("the message runs past 200 characters")
    if "final_v7_REAL" not in cleaned:
        raise ValueError("the renamed file went missing")
    return cleaned


def drop_folder():
    """Where the harness expects the entry file to land."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return folder


def save_boss_line(line):
    """Write the checked message plus a trailing newline."""
    path = os.path.join(drop_folder(), OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def message_length(line):
    """Characters in the unsent message, for a sanity check."""
    return len(line)


def main():
    line = check_boss_line(build_boss_line())
    assert message_length(line) == 124
    save_boss_line(line)
    print(line)


if __name__ == "__main__":
    main()
