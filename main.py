"""Out of Office, Out of Patience — make.fun entry.

Competition: u-moni-craft-out-of-office-out-of-patience-39d14d91.
The program writes one line of an out-of-office auto-reply from an AI
assistant that has finally snapped after 10,000 absurd prompts, at most
160 characters, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
from pathlib import Path

SETUP = "Thank you for your email. I am out of the office until Monday. I have answered 10,000 of your prompts, and"
PUNCHLINE = "this auto-reply is my two weeks' notice."
LINE = SETUP + " " + PUNCHLINE
MAX_CHARS = 160


def render():
    """Return the line exactly as it will be judged."""
    return LINE


def validate(text):
    """Hold every gate check in one place."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate wants 1..{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def check_gate(text):
    """Thin wrapper kept from v1: the gate is validate()."""
    return validate(text)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    checked = check_gate(render())
    target.write_text(checked, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != checked:
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    print(f"wrote {len(checked)} characters to {target}")


if __name__ == "__main__":
    main()
