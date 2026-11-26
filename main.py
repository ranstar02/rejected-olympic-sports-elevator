"""Rejected Olympic Sports — competitive elevator small talk.

Writes one funny single-line sport the Olympics rejected to
/output/entry.txt. Deterministic, no network, no secrets, no env reads.

The gate requires UTF-8 text of 1 to 200 characters, not only white
space, on a single line — so the entry is validated before it is
written, and the file is written with no trailing newline.
"""

from pathlib import Path

ENTRY = (
    "Competitive elevator small talk: two strangers ride twelve floors "
    "in total silence \u2014 the first to say 'so\u2026' is disqualified."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def validate_entry(text: str) -> str:
    """Check the entry against the competition gate; fail loudly if bad."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
