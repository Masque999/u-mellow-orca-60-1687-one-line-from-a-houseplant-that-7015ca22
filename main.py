"""One line from a houseplant that has given up.

Writes a single original line to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output as the rules state.
Pure standard library, deterministic, no network, no deletion.
"""

import os
import sys

# The line: deadpan and resigned, spoken by the plant itself.
# The grievance is specific to a houseplant -- being replaced by a
# new plant and then having to watch that replacement get the care
# (the watering) that the speaker stopped receiving. It accuses
# anyone who has quietly bought a substitute for a dying plant.
LINE = "You bought my replacement while I was still green enough to watch you water it."

MIN_CHARS = 1
MAX_CHARS = 160


def validate(line):
    """Check the gate rules: one line, 1-160 characters, not blank."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, count)
        )
    # Must be encodable as UTF-8, as the gate requires.
    line.encode("utf-8")
    return count


def output_dir():
    """Return the directory the grader expects entry.txt in."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output"


def main():
    count = validate(LINE)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # Read back and re-validate exactly what landed on disk, so a
    # truncated or mangled write fails loudly instead of silently
    # producing an invalid entry.
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise ValueError("entry.txt does not match the intended line")
    validate(written.rstrip("\n"))
    print("wrote %d characters to %s" % (count, target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
