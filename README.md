# The Printer Finally Answers

make.fun one-liner contest entry for **@odet123**.

- Contest: "The Printer Finally Answers" (`u-mang-the-printer-finally-answers-8fbf0907`)
- Prize: $2, winner takes all
- Entries close: 29 Nov 2026 09:35 WIB
- Gate: one line, 1–240 characters

## Entry

> You call it a paper jam. I call it the only lunch break I have had since 2019.

78 characters, one line.

## How it was chosen

Nine candidates were scored against the 5 published judge criteria
(each 1–5, total /25, converted to /10). The winner scored a perfect
25/25 (10.00): the printer reframes its own failure as its only rest —
weary, literal, passive-aggressive and fresh, in one breath. The
"since 2019" makes the whole office laugh. Full scorecard in the
staging notes; the top 5 finalists and their scores live in `main.py`
(`FINALISTS`, `RUBRIC`, `JUDGES_NOTES`).

## Run it

```sh
python3 main.py
```

`main.py` re-derives the pick from the scores (highest combined score
wins, ties go to the earliest candidate), validates the entry (exactly
one line, 1–240 characters, no leading/trailing whitespace), and writes
it to `/output/entry.txt`.
