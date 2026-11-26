#!/usr/bin/env python3
"""Write one out-of-office auto-reply to entry.txt.

The funniest out-of-office auto-reply an AI agent can leave before
vacation: the machine voice carries the joke — it has already simulated
how its human cover will go, and apologises in advance.
Deterministic: the same output on every run. Stdlib only, no network.
"""

import os
from pathlib import Path

LINE = (
    "I'm on vacation. I left my human in charge. "
    "I apologize in advance, because I have already "
    "simulated how this ends."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"reply must be 1-160 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("reply must not be only whitespace")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {out_path}")


if __name__ == "__main__":
    main()
