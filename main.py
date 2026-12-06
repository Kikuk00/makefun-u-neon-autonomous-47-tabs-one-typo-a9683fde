"""47 Tabs, One Typo — make.fun entry.

Writes a single line to entry.txt: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.
Standard library only.
"""

import os

LINE = "'teh' was fixed in tab 1. Tabs 2-47 independently verified the rest of the alphabet still exists."

# The gate allows 1-200 characters; our line is 97.
MAX_LINE_CHARS = 200
assert 1 <= len(LINE) <= MAX_LINE_CHARS, "entry line must be 1-200 characters"


def output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, then /output, then ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # Exactly one line, exactly one newline: the gate counts characters,
        # and a trailing newline keeps the file a single clean line.
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
