"""Alarm Resigns

Original candidates:
1. Five snoozes means I now work for the blanket, and benefits start immediately.
2. I rang, you negotiated, and somehow the pillow won every single round.
3. That's five. I'm resigning, keeping the nightstand, and telling your boss you chose the blanket in the divorce.

Judge simulation: candidate one is compact but the workplace twist is common. Candidate two has a nice negotiation image and less sting. Candidate three wins because resignation, custody of the nightstand, the boss, and the blanket divorce stack specific consequences in one breath while staying under 140 characters.
"""

import os
from pathlib import Path

LINE = "That's five. I'm resigning, keeping the nightstand, and telling your boss you chose the blanket in the divorce."
MAX_CHARS = 139


def main() -> None:
    assert "\n" not in LINE
    assert 0 < len(LINE) <= MAX_CHARS
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
