"""Entry for the make.fun 3-ingredient expensive-tasting recipe bounty.

The entry names exactly three ingredients (seared scallops, browned
butter, and lemon zest) and the patience trick that makes the dish taste
expensive: leaving the scallops untouched so a deep golden crust forms
before the foaming butter is spooned over them. Running this module
validates the entry and writes it, followed by a newline, to the path in
the ``ENTRY_OUT`` environment variable (default ``/output/entry.txt``).
"""

import os
from pathlib import Path

ENTRY = "Seared scallops, browned butter, and lemon zest — patience: leave scallops untouched 90 seconds until a deep golden crust forms, then spoon foaming butter over."


def validate(text):
    """Return ``text`` unchanged if it is a valid entry, else raise.

    A valid entry is a non-empty string of at most 160 characters on a
    single line, with no leading or trailing whitespace. Each violation
    raises ``ValueError`` with a message naming that specific problem,
    so a failing entry can be fixed without guessing which rule broke.
    """
    if not isinstance(text, str):
        raise ValueError(f"ENTRY must be a string, got {type(text).__name__}")
    if not text:
        raise ValueError("ENTRY must not be empty")
    if len(text) > 160:
        raise ValueError(f"ENTRY is {len(text)} characters; maximum is 160")
    if "\n" in text or "\r" in text:
        raise ValueError("ENTRY must be a single line (no newline characters)")
    if text != text.strip():
        raise ValueError("ENTRY must not have leading or trailing whitespace")
    return text


def main():
    """Validate ENTRY and write it plus a trailing newline to ENTRY_OUT."""
    entry = validate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
