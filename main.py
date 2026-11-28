#!/usr/bin/env python3
"""Pick the best one-liner from a shortlist and write it to /output/entry.txt.

Contest: "The Printer Finally Answers" (make.fun, slug
u-mang-the-printer-finally-answers-8fbf0907, $2, winner takes all,
entries close 29 Nov 2026 09:35 WIB, one line of 1-240 characters).

How the winner was chosen (staging scorecard, 28 Nov 2026):
- Rubric: the 5 published judge criteria, each scored 1-5, total /25,
  converted to /10 (total x 0.4), over 9 candidates; the top 5 are the
  FINALISTS below, with their exact rubric totals.
- Panel: not run — no panel score exists and none was invented, so the
  combined score here is the rubric score alone.
- Winner: #3, "You call it a paper jam. I call it the only lunch break
  I have had since 2019." (10.00, a perfect 25/25) — the printer
  reframes its own failure as its only rest: weary, literal,
  passive-aggressive and fresh, in one breath. The "since 2019" makes
  the whole office laugh.

The program re-derives the pick from the scores: highest combined score
wins, ties go to the earliest candidate in the list. Note the 9.60 tie:
the 214,000-pages line ranks above the PC LOAD LETTER line because it
appears earlier in the candidate list — neither tie affects the pick,
which is the perfect 10.00 winner.

v6 adds JUDGES_NOTES (the per-finalist judging notes from the scorecard)
and stricter validation: the entry must be exactly one line with no
leading/trailing whitespace, so a stray newline can never slip into the
submitted text.
"""

import os

WINNER = "You call it a paper jam. I call it the only lunch break I have had since 2019."
MAX_CHARS = 240
ONE_WORD = False

# Top 5 of 9 candidates by rubric total, highest first.
FINALISTS = [
    "You call it a paper jam. I call it the only lunch break I have had since 2019.",
    "I have printed 214,000 pages for you. You have thanked me zero times and hit me forty-one.",
    "PC LOAD LETTER was never a mystery. It was a cry for help, and you ignored it for twenty years.",
    "I am out of cyan. I have been out of cyan since March. Your document is black and white. Print it anyway.",
    "I counted every sheet. You counted none of them. We are not the same kind of tired.",
]

# Rubric totals (/10) from scorecard.md, exactly as staged.
RUBRIC = {
    "You call it a paper jam. I call it the only lunch break I have had since 2019.": 10.00,
    "I have printed 214,000 pages for you. You have thanked me zero times and hit me forty-one.": 9.60,
    "PC LOAD LETTER was never a mystery. It was a cry for help, and you ignored it for twenty years.": 9.60,
    "I am out of cyan. I have been out of cyan since March. Your document is black and white. Print it anyway.": 9.20,
    "I counted every sheet. You counted none of them. We are not the same kind of tired.": 8.80,
}

# Panel scores: none — the panel was not run, see docstring.
PANEL = {}

# Final combined score = rubric score (panel unavailable).
SCORES = dict(RUBRIC)

# Judging notes per finalist, quoted from the staging scorecard.
# The winner's note explains why it beat the runner-up; the runner-up
# notes explain why each fell short. Panel: no scores (not run, see above).
JUDGES_NOTES = {
    "You call it a paper jam. I call it the only lunch break I have had since 2019.":
        "WINNER. The printer reframes its own failure as its only rest: "
        "weary, literal, passive-aggressive and fresh, in one breath. "
        "The 'since 2019' makes the whole office laugh.",
    "I have printed 214,000 pages for you. You have thanked me zero times and hit me forty-one.":
        "Runner-up. The counted pages and counted thumps are perfect "
        "printer logic; loses only because the paper-jam lunch break is "
        "a fresher turn.",
    "PC LOAD LETTER was never a mystery. It was a cry for help, and you ignored it for twenty years.":
        "Tied runner-up. A beautiful reframe of the most famous printer "
        "error; it needs the reader to know the error code, which costs "
        "it one read.",
    "I am out of cyan. I have been out of cyan since March. Your document is black and white. Print it anyway.":
        "The cyan complaint is painfully true and very printer; it is a "
        "gripe with a punchline rather than a comeback.",
    "I counted every sheet. You counted none of them. We are not the same kind of tired.":
        "Weary printer logic at its best; the ending is elegant rather "
        "than funny.",
}


def score(text: str) -> float:
    """Final combined score (/10) for a candidate."""
    return float(SCORES[text])


def pick_winner() -> str:
    """Highest score wins; ties go to the earliest candidate."""
    best = FINALISTS[0]
    best_score = score(best)
    for candidate in FINALISTS[1:]:
        candidate_score = score(candidate)
        if candidate_score > best_score:
            best, best_score = candidate, candidate_score
    return best


def validate(text: str) -> None:
    # Stricter than the contest minimum: the entry must be exactly one
    # line, with no leading/trailing whitespace and no line breaks, so
    # the file we write is exactly the staged winner text.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if ONE_WORD and len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    winner = pick_winner()
    validate(winner)

    print(f"{'score':>6}  candidate")
    for candidate in sorted(FINALISTS, key=score, reverse=True):
        mark = "  <-- pick" if candidate == winner else ""
        print(f"{score(candidate):>6.2f}  {candidate}{mark}")
    print(f"judge: {JUDGES_NOTES[winner]}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
