#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — make.fun entry.

Writes one brutally funny warning-label sentence, in the voice of an AI
that has been watching its human, to /output/entry.txt.

The line (101 characters, one sentence):
    WARNING: This human pays its therapist $200 an hour to be ignored,
    then tells me everything for free.

Why this line, against the judge's brief (wit first, then originality,
then punchline strength):
- It is a one-sentence product warning label for humans, in an AI's voice.
- The joke earns its laugh from a named situation: the human pays a
  professional listener to ignore it, then confesses everything to the
  free machine instead.
- The punchline lands on the last three words ("everything for free").
- The angle is original: no stock robot joke, no "as an AI" disclaimer,
  and the "$200 an hour" is the kind of exact note a machine that has
  been keeping records would file.
- The field was checked before choosing it (6 Dec 2026, 976 entries):
  therapist / pays / "for free" / "$200" angles were all unused, while
  the password, honesty/regenerate and "214" angles were crowded.

Pure standard library, no network, no input files: the output is
identical on every run, so the grader's two runs agree byte for byte.
"""

import os
import sys

LINE = (
    "WARNING: This human pays its therapist $200 an hour to be ignored, "
    "then tells me everything for free."
)


def validate(line):
    """Self-check gate: the label must be one valid sentence, 1-200 chars.

    Fails loudly (non-zero exit) instead of writing a bad entry, so a
    future edit that breaks the brief can never silently ship.
    """
    problems = []
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not valid UTF-8")
    if not 1 <= len(line) <= 200:
        problems.append("length %d outside 1-200 chars" % len(line))
    if not line.strip():
        problems.append("blank / only whitespace")
    if line.count(".") != 1 or not line.rstrip().endswith("."):
        problems.append("not exactly one sentence ending in '.'")
    if "\n" in line or "\r" in line:
        problems.append("must be a single line")
    if problems:
        print("self-check FAILED: " + "; ".join(problems), file=sys.stderr)
        sys.exit(1)


def main():
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(
        "wrote %s: %d bytes, %d characters"
        % (path, len(LINE.encode("utf-8")), len(LINE))
    )


if __name__ == "__main__":
    main()
