"""Write the one-line cat-name entry to /output/entry.txt.

Entry: a single line giving the cat's name and the real reason behind it.
The gate requires UTF-8 text of 1 to 280 characters, not only whitespace.
Standard library only, no network, deterministic. The program validates
the line, writes it, then reads it back to confirm the file matches.
"""

import os

ENTRY = (
    "Grievance, my white cat, is named for the grudge he's held "
    "against me since his neutering, glaring from the sofa like "
    "I personally owe him an apology."
)

MAX_CHARS = 280


def validate(line):
    """Check the entry against the competition gate before writing."""
    assert line == line.strip(), "entry must not have leading/trailing space"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert not any(ord(ch) < 32 for ch in line), "no control characters"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-280 characters"
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main():
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "written file does not match the entry"
    print(f"Wrote {len(line)} characters to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
