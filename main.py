#!/usr/bin/env python3
"""Standup Alibi Sprint entry generator.

Writes one line -- the funniest excuse for missing the morning standup
we could invent -- to /output/entry.txt.

The line was chosen by drafting three candidates and scoring each against
the judge brief's five criteria, in the brief's own priority order:
  1. a genuine one-line excuse for missing the morning standup,
  2. an unexpected twist that still sounds like something a person
     would really say,
  3. a payoff that lands inside the single sentence, in one breath,
  4. a specific, concrete detail that makes the situation vivid,
  5. fresh wording that reads well out loud.

The winning line, B, beat A (smart speaker turning "stand up" into a
workout) and C (cat claiming the keyboard as a heated bed): its twist --
a stuck elevator apologising in three languages -- is the most
unexpected of the three while staying plausible, and its payoff lands
in one clean arc with no second beat diluting it. C's cat-on-keyboard
is a familiar trope, and A leans on a pun rather than a situation.

Deterministic: stdlib only, no randomness, no I/O beyond the single
output file. The entry is 149 characters, inside the gate's 1-180 range.
"""

import os

ENTRY = (
    "I missed standup because the elevator got stuck between floors and "
    "spent twenty minutes apologizing to me in three languages before "
    "the doors opened."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-180
    # characters, not only white space. Fail loudly rather than emit
    # an entry that can never be judged.
    if not (1 <= len(ENTRY) <= 180) or not ENTRY.strip():
        raise ValueError(f"entry fails gate: {len(ENTRY)} characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
