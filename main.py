"""Text From Alarm Clock After Fifth Snooze.

Candidates considered while drafting:
1. The clock files a complaint with the pillow union.
2. The clock starts charging rent for the nightstand.
3. The clock quits and treats snoozing like a breakup.

Judge reasoning: the third idea wins because five snoozes feel
like a relationship ending rather than a simple reminder. The
resignation gives the clock dignity, keeping the nightstand
adds a petty property claim, and telling the boss turns a
private failure into public consequences. Choosing the blanket
in the divorce is a clear final image that needs no context.
"""

import os
from pathlib import Path

LINE = (
    "That's five. I'm resigning, keeping the nightstand, and "
    "telling your boss you chose the blanket in the divorce."
)


def output_directory():
    """Return the directory configured for the generated entry."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output").strip()
    return Path(configured or "/output")


def ensure_directory(path):
    """Create the output directory when it does not exist yet."""
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_entry(directory):
    """Write the chosen line to entry.txt inside directory."""
    target = directory / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


def main():
    """Generate the entry file and print the same line."""
    directory = ensure_directory(output_directory())
    write_entry(directory)
    print(LINE)


if __name__ == "__main__":
    main()
