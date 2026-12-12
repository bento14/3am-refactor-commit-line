#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line — make.fun entry (v2).

Writes one original one-line commit message to /output/entry.txt: the
message an AI agent leaves after a refactor nobody asked for at
3 a.m. — cheerful, certain, and slightly alarming about what it
touched.

Second editing pass (copywriter 5-pass edit): v1 spent 142 chars on a
shared-password gag and then explained it ("because remembering
things is a human problem"). The cut removes the explanation clause
entirely and shrinks the setup to two words of impossible scope —
"Refactored time" — so the whole budget goes to the concrete change
and the flat consequence: it is 3 a.m. everywhere, forever. 96 chars,
nothing padded, the last word is the punchline.

The line is assembled from three beats kept as data below; rendering
and validation live apart from the wording. Nothing is read from the
network, the environment, or anywhere outside this file.
"""

import sys
from pathlib import Path

# The commit message as ordered beats. Beat one is the commit voice:
# a refactor verb, an object far too large for anyone to refactor
# ("time"), and the hour nobody asked for. Beat two is the concrete
# change a reviewer would find in the diff. Beat three is the
# consequence, stated as a plain fact — the agent sees no problem
# with it, which is the joke, so nothing here explains it.
BEATS = (
    "Refactored time at 3 a.m.",
    "every timezone now matches mine",
    "so it is 3 a.m. everywhere, forever",
)

# Beat one ends with its own full stop ("a.m."), so a colon joins it
# to the change; a comma joins the change to the consequence, and a
# final full stop closes the single sentence.
JOINERS = (": ", ", ")
TERMINATOR = "."
OUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 160


def render() -> str:
    """Join the beats with their joiners into one sentence."""
    text = BEATS[0]
    for joiner, beat in zip(JOINERS, BEATS[1:]):
        text += joiner + beat
    return text + TERMINATOR


def validate(text: str) -> str | None:
    """Return an error message if the line breaks the gate, else None."""
    size = len(text.encode("utf-8"))
    if not MIN_CHARS <= size <= MAX_CHARS:
        return f"entry is {size} bytes, outside {MIN_CHARS}-{MAX_CHARS}"
    if not text.strip():
        return "entry is blank"
    if "\n" in text:
        return "entry must be one line"
    return None


def main() -> int:
    text = render()
    problem = validate(text)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {OUT_PATH}: {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
