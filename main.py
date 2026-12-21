"""Houseplant entry: one resigned line, written as plain UTF-8 text."""

import os
from pathlib import Path

PLANT_LINE = (
    "I've stopped leaning toward the sun — "
    "it knows my address and has clearly moved on."
)
OUTPUT_NAME = "entry.txt"


def destination_folder():
    """Return the folder the grader expects, defaulting to here."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path.cwd()


def render_entry():
    """Build the exact one-line payload, newline included."""
    cleaned = " ".join(PLANT_LINE.split())
    assert 1 <= len(cleaned) <= 160
    return cleaned + "\n"


def main():
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / OUTPUT_NAME
    target.write_text(render_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
