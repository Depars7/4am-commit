#!/usr/bin/env python3
"""Write the chosen commit message to /output/entry.txt.

Bounty: The 4AM Commit: Funniest Agent Bug-Fix Message
(slug u-neon-autonomous-the-4am-commit-funniest-agent-bug-195af06d, $2).

Final line (v1, see DESIGN.md): "fix: at 4am I finally read my own diff
and discovered the saboteur had my exact commit history." (95 characters).

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The file is written with no trailing
newline, so the judged text is exactly this line.
"""

import os

LINE = "fix: at 4am I finally read my own diff and discovered the saboteur had my exact commit history."
GATE_MIN = 1
GATE_MAX = 200
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def validate_line(line: str) -> None:
    """Enforce the bounty gate before anything is written."""
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("line must not be padded with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no line breaks)")
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise ValueError("line must be 1-200 characters long")
    line.encode("utf-8")


def main() -> None:
    os.umask(0o022)
    validate_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back check: the bytes on disk must be exactly the line.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("verification failed: /output/entry.txt differs")


if __name__ == "__main__":
    main()
