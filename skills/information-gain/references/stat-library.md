# Citable stat library

Save as `stats.csv` so `stat_check.py` can read it. The row below is illustrative.

| id | quote | source_inside | count | sample | date_from | date_to | how_counted | attribution | question_answered | used_on | status | last_reviewed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S01 | Of 310 hoods we cleaned in 2025, 41 percent were overdue for their cooking volume | Job records | 127 | 310 | 2025-01-01 | 2025-12-31 | Hoods where grease depth passed the limit for the site's cooking volume | [Brand] analysis of 310 hood cleanings, 2025 | How often should a restaurant clean its hood | /hood-cleaning-frequency/ | live | 2026-01-15 |

**Status values.** draft, approved, live, retired. Only approved and live rows may be quoted.

## Quality bar

- Sample, date range and counting rule on every row.
- Wording fixed. Writers paste it.
- Reviewed every six months. Outdated rows are retired with the date, not deleted.
- When a figure is updated, every address in "used on" is updated the same day.

## Counting sheet

Fill this before counting.

```
Question the fact answers   <one line>
What counts                 <one sentence, no judgement words>
Records used                <system, all or random pick>
Period                      <from> to <to>
Left out                    <n, reason>
Doubles removed             <how>
Who is not in these records <the bias>
Counted by, on              <name, date>
```

## Data study outline

1. The question or debate the study settles, in one line, and the answer.
2. Three to five findings, each one sentence with a number.
3. What was counted, how, the sample and the period.
4. One chart per finding, with the figures also in text or a table.
5. What it means for the reader.
6. What the data cannot tell, in plain words.
7. The method in full, and a downloadable table with no personal data.
8. How to cite it, one line ready to copy.
9. Author, date, and when it will be repeated.

## Common ways a true number misleads

| Trap | Example | Fix |
|---|---|---|
| Only problem cases | A repair shop says most boilers fail at year eight | Say "of the boilers brought to us" |
| Survivors only | Average result of clients who stayed | Include those who left, or say they are missing |
| Tiny group inside a big sample | "In Leeds, 100 percent", from two jobs | Give the count |
| Average bent by one case | Mean project cost | Use the median and the usual range |
| Percent of a percent | "Doubled", from 1 to 2 cases | Give both counts |
| Changed definition | This year counts repeat visits | Recount both years by one rule |
| Two samples added up | Survey and tickets mixed | Report them apart |
