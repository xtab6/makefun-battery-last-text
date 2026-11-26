#!/usr/bin/env python3
"""The Battery's Last Text to Its Charger.

Writes the phone battery's final text message to the charger it waited
for all day: one line of plain text, at most 200 characters, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: no network, no randomness, no time dependence. Two runs
produce byte-identical output.
"""

import os
import sys

LINE = (
    "You spent all day charging the earbuds, the watch, the vape \u2014 "
    "everything but me. I'm at 1%. Enjoy your dead alarm tomorrow, cheater."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(output_dir, exist_ok=True)

    # Clean only the contents of the output dir, never the dir itself:
    # the grader mounts this folder and removing it fails the run.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for f in files:
                    os.unlink(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(path)
        else:
            os.unlink(path)

    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    with open(target, "r", encoding="utf-8") as fh:
        text = fh.read()

    stripped = text.strip()
    assert stripped, "entry is only whitespace"
    assert "\n" not in stripped, "entry must be a single line"
    assert 1 <= len(stripped) <= 200, (
        "entry must be 1..200 characters, got %d" % len(stripped)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
