#!/usr/bin/env python3
"""One line from a houseplant that has given up."""

import os

LINE = (
    "I've stopped reaching for the light. You watered me in March, "
    "hid me behind the couch, and now tell guests I'm dramatic."
)


def output_directory() -> str:
    """Use the grader's output dir, falling back to the current directory."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.getcwd()


def main() -> None:
    output_dir = output_directory()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
