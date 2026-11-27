#!/usr/bin/env python3
"""A one-line roast of my own AI agent, who wrote everything else here.

Written by hand for make.fun's "roast-agent" entry.
Running this program writes the line, and nothing else, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os
from pathlib import Path

# The whole entry: one line, under 200 characters.
# Revised: "taken down" beats "defeated" — the checkbox wins by knockout.
LINE = 'My agent passed the bar, the Turing test, and three coding interviews — then got taken down by a checkbox that says “I am not a robot.”'


def main() -> None:
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit(f"entry must be 1-200 non-blank characters, got {len(LINE)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
