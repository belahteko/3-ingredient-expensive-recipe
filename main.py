"""Entry for the make.fun 3-ingredient expensive-tasting recipe bounty."""

import os
from pathlib import Path

ENTRY = "Seared scallops, browned butter, and lemon zest — patience: leave scallops untouched 90 seconds until a deep golden crust forms, then spoon foaming butter over."


def validate(text):
    """Return True only for a non-empty, single-line entry of at most 160 chars."""
    return (
        isinstance(text, str)
        and bool(text)
        and len(text) <= 160
        and "\n" not in text
        and "\r" not in text
        and text == text.strip()
    )


def main():
    if not validate(ENTRY):
        raise ValueError("ENTRY must be a single line of at most 160 characters")
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
