#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to ``$MAKEFUN_OUTPUT_DIR/entry.txt``: a single line, no trailing
newline, pure standard library, fully deterministic.
"""

import os
import stat

# The entry: the plant's own voice, judging its human. One concrete
# detail (the window "promotion") carries the joke; nothing else
# is needed, so nothing else is spent.
ENTRY = (
    "Review: five stars for sunlight, one for watering \u2014 "
    "he moved me closer to the window and called it a promotion."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Restrict permissions on the output file only; never chmod the
    # output directory, which the grader may not own.
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
