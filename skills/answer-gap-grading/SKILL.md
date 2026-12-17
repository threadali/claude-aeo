---
name: answer-gap-grading
description: Grade how weak AI engines' answers are for each target question, then score and rank the questions so content goes first where AI answers are hedged, generic or wrong and the business can supply the missing facts. Use when asked which AEO topics to write first, where AI answers are weak, how to prioritise a question list for AI search, find content gaps in ChatGPT or Perplexity answers, or build a phased AEO content plan.
metadata:
  version: 1.0.0
---

# Answer gap grading

An engine that already gives a strong, well sourced answer is hard to break into. An engine that hedges, changes the question or cites thin sources is waiting for a better source. Grade the answers, then write for the weak ones you can fix.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Run each question** in at least two engines, two or three times each, logged out. Use the log from `ai-visibility-baseline` when it exists.
2. **Look for weak answer signs.** Hedging ("it depends", "consult a professional" with nothing else), vague superlatives with no names or numbers, answering a different or broader question, changing topic, citing sources that do not match the question, contradicting itself across runs, outdated facts.
3. **Grade each question.**
   - Weak. Two or more signs, or no useful answer. Highest opportunity.
   - Mixed. One sign, partial coverage, or engines disagree.
   - Strong. Specific, sourced and consistent across engines and runs.
4. **Score three things from 1 to 5.**
   - Gap. How weak the answers are.
   - Fit. How close the question is to what the business sells and who it sells to.
   - Proof. How well the business can supply facts others lack, such as its own data, local detail or customer results.
5. **Sort into waves by the weakest score, not the total.** A total hides a fatal gap, a question with a wide open answer but nothing the business can prove scores well on the sum and still fails.
   - First wave. Gap 4 or 5, proof 4 or 5, fit 3 or more. The answer is weak and the business can fill it.
   - Next. Every score 3 or more, but not first wave.
   - Waits. Any score of 1 or 2.
   Show the total as well and use it only to order questions inside a wave.
6. **Plan the waves.** Publish at the pace the team can hold to the `answer-first-writing` standard. A rushed page with no original fact will not be cited, so speed does not help. Recheck answers only after the engines have fetched the new pages (check server logs or the referrers in `citation-tracking`), then rerun the questions. Start the next wave when the first wave's results are read, not on a fixed date.

## Output format
A table with the columns question, persona, stage, grade, signs seen, gap, fit, proof, total, wave. Keep the person's own labels for each question (Q1, Q2 and so on) in every table and sentence, even when rows are sorted by wave. A new rank number next to their labels gets misread. Then the first wave list with one line on what fact the page will add that the engines lack.

## Rules that matter
- Grade from what the engines returned, never from a guess. Unrun questions are "not graded".
- Grades drift as engines learn. Regrade every quarter.
- A weak answer the business cannot add proof to is not an opportunity. Proof decides.
- Hand the first wave to `fan-out-map`.
