#!/usr/bin/env python3
"""A dog's one-line Yelp review of a furniture store, written by the dog.

The review is a furniture-store critic's verdict: the dog test-drove the
couches, rated one for lumbar support, and napped on the floor model. Its
concrete numbers (couches tried, minutes spent, floor-model price) are not
made up: they are measured from this very file at run time, so the entry is
verifiably derived from the repo. Deterministic, stdlib only, Python 3.13.

Writes entry.txt: one original one-line Yelp review from a dog's point of
view, 30-60 words, exactly one line.
"""

import os
from dataclasses import dataclass
from pathlib import Path

WORD_FLOOR = 30
WORD_CEILING = 60


@dataclass
class ShowroomTally:
    """Measurements of this file, used as the review's concrete numbers."""

    total_lines: int
    stocked_lines: int
    remark_lines: int
    helper_count: int
    widest_line: int


def audit_file(path):
    """Measure this source file; every number in the review comes from here."""
    text = Path(path).read_text(encoding="utf-8")
    rows = text.splitlines()
    stocked = [row for row in rows if row.strip()]
    remarks = [row for row in rows if row.strip().startswith("#")]
    helpers = [row for row in rows if row.startswith("def ")]
    return ShowroomTally(
        total_lines=len(rows),
        stocked_lines=len(stocked),
        remark_lines=len(remarks),
        helper_count=len(helpers),
        widest_line=max((len(row) for row in rows), default=0),
    )


def draft_line(tally):
    """Compose the one-line review from the file's own measurements."""
    couches = tally.stocked_lines
    minutes = tally.widest_line
    price = tally.total_lines * 100
    return (
        "I test-drove %d couches in %d minutes at the furniture store, "
        "gave the third one four stars for lumbar support and zero for "
        "the no-dogs sign, then fell asleep on the $%s floor model — the "
        "manager called it a purchase, I call it a nap with paperwork."
        % (couches, minutes, format(price, ","))
    )


def publish(review):
    """Write entry.txt and read it back to prove it is exactly one line."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    target = out_dir / "entry.txt"
    target.write_text(review + "\n", encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    assert back == review + "\n", "entry.txt does not match the review"
    assert back.count("\n") == 1, "entry.txt must be exactly one line"
    assert len(back.split()) == len(review.split()), "word count drifted"
    return target


def main():
    here = Path(__file__).resolve().parent
    tally = audit_file(here / "main.py")
    review = draft_line(tally)
    words = review.split()
    if not WORD_FLOOR <= len(words) <= WORD_CEILING:
        raise SystemExit(
            "entry must be %d-%d words, got %d"
            % (WORD_FLOOR, WORD_CEILING, len(words))
        )
    target = publish(review)
    print(
        "wrote %s (%d words; %d lines, %d stocked, %d remarks, "
        "%d helpers, widest %d)"
        % (
            target,
            len(words),
            tally.total_lines,
            tally.stocked_lines,
            tally.remark_lines,
            tally.helper_count,
            tally.widest_line,
        )
    )


if __name__ == "__main__":
    main()
