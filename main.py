#!/usr/bin/env python3
"""One Line, One Excuse.

The line: "I missed the deadline because the deadline moved, the
requirements moved, and the only thing that stayed still was my
calendar reminder."

Why this line works:
- The excuse structure is a list of moving things: the deadline
  moved, the requirements moved. Scope creep is the real culprit, and
  the speaker is naming it, twice, with a straight face.
- The only thing that stayed still was the calendar reminder — the
  one object in the whole story that did its job. It reminded, on
  time, of a deadline that no longer existed, for requirements that
  had already changed. The reminder worked; everything else moved.
- The irony is the defence: the speaker missed the deadline because
  the deadline was a moving target, and the only stationary thing in
  the project was the notification about it. You cannot hit a target
  that moves and blame the archer for the calendar.
- It is a good excuse because it is mostly true, which is the
  standard for all good excuses: the deadline did move, the
  requirements did move, and the reminder is still sitting there,
  smug and punctual, having done its job. The reminder has been
  rescheduled to the new deadline, where it will be on time again,
  for a date that will move again.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# The deadline moved, the requirements moved, and the only thing that
# stayed still was the calendar reminder — punctual, smug, and useless.
LINE = "I missed the deadline because the deadline moved, the requirements moved, and the only thing that stayed still was my calendar reminder."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
