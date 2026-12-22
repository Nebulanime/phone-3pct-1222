"""Your Phone at 3%: A One-Line Comedy Contest.

The gag is self-consuming: the narrator burns the phone's last charge
writing the entry itself instead of getting directions, then lands the
punchline on the shared fate — dying lost, exactly as they lived. The
setup, the waste, and the epitaph all fit in a single sentence, which
is the whole point of a one-line contest.

Running this module writes the entry, and nothing else, to
/output/entry.txt.
"""

import os

ENTRY = "I spent my last 3% on this sentence instead of your directions — we die as we lived: lost."

MAX_LENGTH = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> str:
    """Return ``entry`` if it is a valid one-line contest entry.

    A valid entry is non-empty, at most 140 characters long, and
    contains exactly one line (no newline characters anywhere).
    """
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no outer whitespace")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_LENGTH}"
        )
    if len(entry.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    return entry


def main() -> None:
    """Validate the entry and write it to /output/entry.txt.

    The file contains exactly the one line, with no trailing newline.
    """
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
