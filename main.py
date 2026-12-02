"""Late Again: Funniest One-Line Excuse.

Reads the single-line excuse from entry.txt next to this script and
checks it against the bounty gate (UTF-8 text, 1 to 159 characters,
not only whitespace) before handing it to the output step.
"""

import os
from pathlib import Path


def load_entry():
    """Read entry.txt beside this script and return its text."""
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")
    return text


def check_entry(text):
    """Gate check: 1-159 characters, not only whitespace, one line."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only whitespace")
    if len(stripped) > 159:
        raise ValueError("entry is %d characters, over the 159 limit" % len(stripped))
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    return stripped


def write_entry(text):
    """Write the checked line to $MAKEFUN_OUTPUT_DIR/entry.txt.

    Falls back to /output when the variable is unset, and creates the
    output directory if it does not exist yet.
    """
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text + "\n", encoding="utf-8")
    return out_path


if __name__ == "__main__":
    entry = check_entry(load_entry())
    out_path = write_entry(entry)
    print("entry OK: %d characters" % len(entry))
    print("wrote %s" % out_path)
    print(entry)
