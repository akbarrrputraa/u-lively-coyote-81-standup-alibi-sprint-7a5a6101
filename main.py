#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun program/v1 entry.

Prints a single sentence: the funniest excuse for missing the
morning standup meeting. One line, one breath, concrete detail.
Stdlib only, fully deterministic.
"""

ALIBI = (
    "Sorry I missed standup \u2014 I joined the wrong call and spent twenty "
    "minutes nodding through a stranger's quarterly review before "
    "realising none of you were in the room."
)


def main() -> None:
    print(ALIBI)


if __name__ == "__main__":
    main()
