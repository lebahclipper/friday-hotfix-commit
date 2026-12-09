#!/usr/bin/env python3
"""Friday 5 PM hotfix commit message generator.

Writes one sharp git commit subject line for a Friday 5 PM production
hotfix to /output/entry.txt. No network, no dependencies, deterministic:
the same line is produced on every run.
"""

import os

# The commit line is composed from its parts so each piece of the story
# — the hour, what broke, and that it is fixed — stays visible in code.
SCOPE = "hotfix"
WHEN = "Friday 5pm deploy"
BROKE = "killed checkout"
FIXED = "restored for the weekend"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 100


def build_message() -> str:
    """Compose the single commit subject line."""
    return f"{SCOPE}: {WHEN} {BROKE}; {FIXED}"


def validate(line: str) -> str:
    """Enforce the competition gate: 1-100 chars, one line, not blank."""
    line = line.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(line)} chars, over the 100-char gate")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    return line


def write_entry(line: str) -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


def main() -> None:
    write_entry(validate(build_message()))


if __name__ == "__main__":
    main()
