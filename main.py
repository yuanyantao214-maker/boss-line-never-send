"""One Line to Your Boss You'd Never Send."""

import os

ENTRY_LINE = (
    "Per your 6 p.m. Friday 'quick question': the file was "
    "final_v7_REAL, the meeting was an email, and my weekend "
    "just resigned."
)
MAX_CHARS = 200


def normalize_whitespace(text):
    return " ".join(text.split())


def validate_line(line):
    line = normalize_whitespace(line)
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry line is over the character limit")
    return line


def entry_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def write_entry(line):
    with open(entry_path(), "w", encoding="utf-8") as stream:
        stream.write(line + "\n")


def main():
    line = validate_line(ENTRY_LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
