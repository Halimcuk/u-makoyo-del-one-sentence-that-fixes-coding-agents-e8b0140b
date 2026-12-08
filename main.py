"""Write the competition entry line to entry.txt.

The entry is one system-prompt sentence for an AI coding agent. It
targets the broken verification loop: an agent claiming work is done
without ever running the check that would prove it. The line is kept
short enough to paste into a system prompt or CLAUDE.md unchanged.
"""

import os
import shutil
import sys

ENTRY = (
    "Before saying a task is done, run the exact command that proves it and "
    "paste its passing output; if you cannot run it, say so instead of "
    "calling it done."
)


def resolve_output_dir():
    """Resolve the output directory, preferring MAKEFUN_OUTPUT_DIR."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    line = ENTRY
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, "entry must be 1 to 199 characters, got %d" % len(line)
    assert line.strip(), "entry must not be only whitespace"

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
