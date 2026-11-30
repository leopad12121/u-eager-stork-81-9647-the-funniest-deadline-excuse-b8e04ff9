"""Write the funniest deadline excuse, in one line, to /output/entry.txt.

The excuse is a wrong-attachment confession: the file sent at 11:59pm was
47 pages of grocery lists instead of the report. One line, no setup it does
not need. Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

EXCUSE = "I hit send at 11:59pm, but I'd attached 47 pages of my grocery lists instead of the report."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
