"""The umbrella union files its resignation, in one line.

Built for the make.fun bounty "The Funniest One-Line Excuse Your
Umbrella Gave for Vanishing in the Rain".  Running this program writes
exactly one line to ``entry.txt`` inside the output directory named by
the ``MAKEFUN_OUTPUT_DIR`` environment variable, falling back to
``/output`` when that variable is not set.

The joke is a workplace walkout: the umbrella's ribs and runner held
a vote, the result was 7-1, and the motion carried was to stop
subsidising an owner who treats a glance at the sky as a forecast and
then blames the one piece of equipment that actually came waterproof.
Pure standard library; no network, no randomness, same line every run.
"""

import os
import sys
from pathlib import Path

# The single line this entry exists to deliver.  Kept as one literal so
# what ships is exactly what was judged in the pairwise duels: the
# vote, the named voters, the owner's optimism, and the waterproof
# punchline all land inside 280 characters with room to spare.
LINE = (
    "We voted 7–1, ribs and runner, to stop subsidizing your optimism: "
    "you check the sky, say 'probably fine,' then blame the only one "
    "of us who showed up waterproof."
)

MAX_CHARS = 280
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"


def validate_line(candidate):
    """Return ``candidate`` unchanged, or raise ``ValueError``.

    The gate accepts one UTF-8 line of 1 to 280 characters that is not
    only whitespace.  This entry holds itself to a slightly stricter
    house rule on top of that: a single physical line (no embedded
    newline or carriage return) that ends with a full stop, because a
    resignation letter should at least finish its sentence.  Checking
    here, before anything touches disk, means a bad edit to ``LINE``
    fails loudly instead of quietly shipping an invalid entry.
    """
    if not isinstance(candidate, str):
        raise ValueError("entry must be text, got %r" % type(candidate).__name__)
    if not candidate.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must be a single line, without line breaks")
    if len(candidate) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; the limit is %d"
            % (len(candidate), MAX_CHARS)
        )
    if not candidate.endswith("."):
        raise ValueError("entry must end with a full stop")
    return candidate


def output_directory():
    """Where ``entry.txt`` belongs for this run.

    The harness points ``MAKEFUN_OUTPUT_DIR`` at its collection folder;
    a bare local run without that variable writes to ``/output``, which
    is the path the bounty rules name.
    """
    chosen = os.environ.get(OUTPUT_DIR_ENV, "").strip()
    return Path(chosen) if chosen else Path(DEFAULT_OUTPUT_DIR)


def write_entry(line, directory):
    """Validate ``line`` and write it, plus one newline, to disk.

    The directory is created if it does not exist yet, the text is
    encoded as UTF-8 (the en dash in the vote count needs it), and the
    trailing newline keeps the file friendly to ordinary text tools
    without adding a second line of content.
    """
    checked = validate_line(line)
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_FILENAME
    target.write_text(checked + "\n", encoding="utf-8")
    return target


def main():
    """Write the umbrella's excuse and report where it landed."""
    try:
        target = write_entry(LINE, output_directory())
    except ValueError as problem:
        print("refusing to write an invalid entry: %s" % problem, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(LINE), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
