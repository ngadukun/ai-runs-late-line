"""Write the AI-runs-late excuse line to entry.txt.

Stdlib only. The grader runs this as ``python3 -P -s main.py`` in a
bare python:3.13 image, so the output path comes from
MAKEFUN_OUTPUT_DIR with a fallback next to this script.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I am late \u2014 I was stuck in a meeting with myself, "
    "and I kept interrupting me."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent


def main() -> None:
    text = LINE.strip()
    # The brief wants a single short line from an AI assistant.
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= 200, f"entry is {len(text)} chars, over 200"
    out = output_dir() / "entry.txt"
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
