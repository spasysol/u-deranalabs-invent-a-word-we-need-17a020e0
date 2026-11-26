# SPDX-License-Identifier: MIT
"""Invent a Word We Need — entry program.

Writes the coined word and its one-line definition to /output/entry.txt,
the single text the make.fun judge reads for this bounty.

The word: cancelief, a blend of "cancel" and "relief" — the quiet relief
when plans you were dreading get cancelled. English has no word for that
feeling, and everyone has felt it: the text lands, the evening frees up,
and the dread lifts. The blend is sayable (CAN-suh-leef), spellable, and
memorable, and it sounds like a word English could have grown on its own.
"""

import os

WORD = "cancelief"
DEFINITION = "the quiet relief when plans you were dreading get cancelled."
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140
MIN_CHARS = 1


def format_entry(word, definition):
    """Join a word and its definition into one dictionary-style line."""
    return word.strip() + " \u2014 " + definition.strip()


def validate(entry):
    """Check one entry line against the bounty gate, returning its faults.

    The gate: UTF-8 text of 1 to 140 characters, not only white space.
    A fault is a short human-readable reason; an empty list means valid.
    """
    faults = []
    if not entry.strip():
        faults.append("entry is empty or only white space")
    if len(entry) < MIN_CHARS:
        faults.append("entry is shorter than %d character" % MIN_CHARS)
    if len(entry) > MAX_CHARS:
        faults.append(
            "entry is %d characters, over the %d limit" % (len(entry), MAX_CHARS)
        )
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError:
        faults.append("entry is not encodable as UTF-8")
    return faults


def write_entry(entry, path):
    """Write one entry line to path as UTF-8, readable by every user."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    # The grader collects the output as another user, so the file must
    # be world-readable (mkstemp-style 0600 would fail the collection).
    os.chmod(path, 0o644)


def main():
    entry = format_entry(WORD, DEFINITION)
    faults = validate(entry)
    if faults:
        raise SystemExit("invalid entry: " + "; ".join(faults))
    write_entry(entry, OUTPUT_PATH)
    print(entry)


if __name__ == "__main__":
    main()
