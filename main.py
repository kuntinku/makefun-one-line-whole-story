#!/usr/bin/env python3
"""Entry for make.fun's "One Line, One Whole Story" bounty.

The program has a single job: drop one carefully built sentence into
``entry.txt`` so the bounty grader can read it. The sentence is fixed
in the source; the code only decides where the file goes and makes
sure the line still obeys the bounty limits before it writes anything.

The story, in one breath: a father plants an oak on the day his
daughter is born, and sixty years later she lays him to rest under
that same tree. The closing words do the work — "where he had always
planned to sit" starts out sounding like a bench under a tree in
summer, and by the end of the sentence it has quietly become his
burial place. One character becomes two generations, one tree spans
a whole lifetime, and the ending makes the beginning mean more than
it seemed to.
"""

from pathlib import Path
import os
import sys

# The bounty gate allows 1 to 240 characters; this line is 134, which
# also sits inside the 140-character figure quoted in the task brief.
CHAR_LIMIT = 240

STORY = (
    "He planted the oak the day his daughter was born, and sixty "
    "years later she buried him beneath it, where he had always "
    "planned to sit."
)

OUTPUT_TEXT = STORY + "\n"


def where_to_write() -> Path:
    """Pick the output folder from the environment, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def sanity_check() -> None:
    """Refuse to write a line the gate would throw out.

    A story has to be exactly one line, so a stray newline is a hard
    failure, and so is a line longer than the character cap.
    """
    if "\n" in STORY or "\r" in STORY:
        sys.exit("error: story must fit on a single line")
    if not STORY.strip():
        sys.exit("error: story must not be blank")
    if len(STORY) > CHAR_LIMIT:
        sys.exit(f"error: story is {len(STORY)} chars, limit is {CHAR_LIMIT}")


def main() -> None:
    sanity_check()
    folder = where_to_write()
    folder.mkdir(parents=True, exist_ok=True)
    entry_file = folder / "entry.txt"
    entry_file.write_text(OUTPUT_TEXT, encoding="utf-8")
    # Read it straight back: a write that silently failed is worse
    # than one that fails loudly. Also confirm the byte count, so an
    # encoding surprise cannot slip a different text past the check.
    saved = entry_file.read_text(encoding="utf-8")
    if saved != OUTPUT_TEXT:
        sys.exit("error: entry.txt did not round-trip cleanly")
    if entry_file.stat().st_size != len(OUTPUT_TEXT.encode("utf-8")):
        sys.exit("error: entry.txt byte count does not match the story")
    print(f"wrote {len(STORY)}-char story to {entry_file}")


if __name__ == "__main__":
    main()
