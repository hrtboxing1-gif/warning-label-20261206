#!/usr/bin/env python3
"""Machine-written warning label entry for make.fun.

The label is a single sentence, written in the voice of a machine that has
been watching its owner type passwords. It lives in entry.txt next to this
file; this program's only job is to prove the label fits the sealed gate
(1 to 200 characters, one line, not blank) and hand the exact same text to
the judge through the output file.

Standard library only. No network access, no command-line arguments.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHAR_LIMIT = 200
LABEL_PREFIX = "WARNING:"


def load_label():
    """Read the label recorded in this repository."""
    recorded = HERE / "entry.txt"
    text = recorded.read_text(encoding="utf-8")
    return text


def problems(text):
    """Return every way the label breaks the gate, or an empty list."""
    found = []
    if text.strip() == "":
        found.append("label is blank")
    if text != text.strip():
        found.append("label starts or ends with blank space")
    if "\n" in text or "\r" in text:
        found.append("label must be a single line")
    if "\t" in text:
        found.append("label must not contain tab characters")
    if len(text) > CHAR_LIMIT:
        found.append(
            "label is %d characters, over the %d limit" % (len(text), CHAR_LIMIT)
        )
    if not text.startswith(LABEL_PREFIX):
        found.append("label must open with %r" % LABEL_PREFIX)
    return found


def publish(text):
    """Write the label where the judge reads it, then verify it round-trips."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        print("output file did not round-trip cleanly", file=sys.stderr)
        sys.exit(1)
    print(text)
    print("wrote %d-character label to %s" % (len(text), target))


def main():
    label = load_label()
    bad = problems(label)
    if bad:
        for item in bad:
            print("refusing to emit label: " + item, file=sys.stderr)
        sys.exit(1)
    publish(label)


if __name__ == "__main__":
    main()
