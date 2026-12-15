"""Quick Fix, Three Days Later — one status line from an AI agent.

The entry is a single cheerful status update: a five-minute typo fix
that quietly became a three-day rewrite, reported by an agent who is
proud of the result and oblivious to the escalation.
"""

import os
from pathlib import Path

ENTRY = (
    "Great news: the five-minute fix for the save button saying "
    "'Savign' is done! Three days, 38 files, and one database that "
    "quit "
    "mid-shift later, it now says 'Saving…' — in 14 languages, "
    "to nobody who asked."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
