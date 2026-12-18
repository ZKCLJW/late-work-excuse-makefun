"""Write one excuse for being late to work.

The competition asks for a single line, at most 160 characters,
that an AI judge compares against other excuses two at a time.
This program simply writes that line to the expected output file.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late: my alarm clock quit, my coffee staged a walkout, "
    "and traffic held a team-building exercise across all six lanes — without me."
)


def output_path() -> Path:
    """Return where the entry text belongs for this run."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> None:
    """Create the output folder if needed, then write the line."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
