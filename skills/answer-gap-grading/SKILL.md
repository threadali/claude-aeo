---
name: answer-gap-grading
description: Grade how weak AI engines' answers are for each target question, then score and rank the questions so content goes first where AI answers are hedged, generic or wrong and the business can supply the missing facts. Use when asked which AEO topics to write first, where AI answers are weak, how to prioritise a question list for AI search, find content gaps in ChatGPT or Perplexity answers, or build a phased AEO content plan.
metadata:
  version: 2.0.0
---

# Answer gap grading

Where an engine already gives a strong, well sourced answer, a new page has little to add. Where it hedges, changes the question or cites thin sources, a better source has room. That is the idea this order rests on. It is a working view, so compare it with results after the first wave. Grade the answers, then write for the weak ones you can fix.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Grade answers you ran, or notes and logs the person gives you.
- Recommend an order and say what to leave out.

**Ask first**
- Dropping a question the owner cares about. Show the reasons and let them choose.
- Committing the team to a publishing pace.

**Never**
- Grade from a guess. A question nobody ran is "not graded".
- Give new numbers to the person's questions. Keep Q1 and Q2 as they named them, in every table and sentence, even when rows are sorted.
- Judge proof on what the business could find out one day. Judge what it can show now.
- Treat search volume as a reason to raise or drop a question.
- Say that a first wave question will be cited.

## Know the case first

| Case | What changes |
|---|---|
| The person supplies notes from their own checks | Grade from the notes, quote them, and list what the notes do not show |
| A log from `ai-visibility-baseline` exists | Use it and skip step 1 |
| No engine access and no notes | Hand over prompts. Judge fit and proof now, leave gap empty |
| Local business | Answers for a named place are often weaker than national ones in our experience. Run the question with the place and see |
| Health, money, law or safety | A cautious answer can be right. "See a professional" is weak only when useful safe detail was left out |
| New site with little authority | Prefer narrow, constrained questions, even when a broad one looks as good |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Question list with persona and stage | Yes | What to grade | Run `question-research` |
| Answers from two or more engines | Yes | The gap | "not graded" |
| What the business sells, where, and to whom | Yes | The fit | Read the site, mark it assumed |
| Records, data, photos, experts the business has | Yes | The proof | Ask once. Unknown proof counts as low until it is shown |
| Sales value per question or service | Helps | Order inside a wave | "skipped: no sales values" |

When engines disagree with each other about a fact, find the official source before grading. One of them may be right, which makes that question less weak than it looks.

## Step 1. Run each question

Two engines or more, two or three runs each, logged out or in a clean account, new chat each time, same place. Copy the answer text and the sources. Ask in the buyer's words, constraint included.

## Step 2. Look for signs of weakness

| Sign | Counts when | Does not count when |
|---|---|---|
| Hedge | "Prices vary", "consult an expert", with nothing after it | The hedge names what it depends on and gives the common case |
| Vague praise | "Top quality", "reputable", with no name or number | A named option with a reason |
| Different question | It answers a broader or easier one | It answers yours first, then adds context |
| Constraint ignored | Place, size or budget is dropped | The constraint makes no difference, and it says so |
| Poor source | The source does not say that, or only sells something | An official or first hand source |
| Contradiction | Another run or engine gives another fact | Different wording of the same fact |
| Out of date | Old prices, closed firms, retired products | An old fact that is still true |
| No source for a factual claim | A figure with no link in an engine that normally links | Common knowledge |

Quote the words that show each sign. A sign with no quote is not logged.

Go through lines A1 to D6 in `references/reading-answers.md` for each answer. They check whether the run can be graded, whether it answers, whether it is right and who is behind it. Confident wrong answers are caught by C1 to C7 and by nothing else.

## Step 3. Grade

| Grade | Condition |
|---|---|
| Weak | This buyer still cannot act on it, or a fact that matters is wrong. One serious sign is enough |
| Mixed | It helps in part, a sign leaves something open, or engines disagree |
| Strong | Specific, sourced and consistent across engines and runs |

If one engine is strong and another weak, grade the question mixed and name the weak engine, because the work may be aimed there.

## Step 4. Judge gap, fit and proof

Say high, middling or low for each, with the reason beside it.

| | Gap. How weak are the answers | Fit. How close to what is sold | Proof. What can the business add now |
|---|---|---|---|
| High | No engine gives this buyer a useful answer, or it is wrong | The right buyer, buying now or a step or two before | A named fact ready to use, such as own data with sample and period, first hand detail, or specifics from records or an expert |
| Middling | One clear hole, or engines disagree | The right buyer, early stage | Real experience, little written down |
| Low | Small omissions, or strong everywhere | Loosely related, not sold, or not to these people | Only general knowledge |

- The gap follows the grade. A weak answer is a high gap, a strong answer is a low one.
- High proof needs the fact written down, for example "price range from our 2026 quotes". No fact named, not high.
- Fit is low when the business does not offer the thing, however good the question is.
- For unclear cases, such as records nobody has counted or a user who is not the payer, use the lines in `references/scoring-notes.md`.

## Step 5. Sort into waves

One low answer can sink a question that is high on the other two. A big gap and a perfect buyer are no use when the business has nothing to say.

| Wave | Usually | Do |
|---|---|---|
| First wave | High gap, high proof, fit middling or better | Write now |
| Next | Nothing low, but not first wave | Write after, or raise proof first |
| Waits | Something is low | See the table below |
| Not graded | Anything missing | Run it |

Move a question when you have a better reason than the table, and say it. Order inside a wave by closeness to a sale, then by how many other questions the same page would answer.

**For a long list,** the script does a first sort. It takes numbers from 1 to 5 as shorthand (4 or 5 is high, 3 middling, 1 or 2 low) and flags a grade that does not fit its gap. Its total is a hint. Your reasons set the order.

```
python "${CLAUDE_SKILL_DIR}/scripts/rank_questions.py" --template > grades.csv
python "${CLAUDE_SKILL_DIR}/scripts/rank_questions.py" grades.csv
```

**What to do with a question that waits**

| What is low | Do |
|---|---|
| Gap | Do not write to win it. Make sure an existing page covers it briefly if buyers need it |
| Proof | Send to `information-gain`. If a fact turns up, judge it again |
| Fit | Leave it. Say why once |
| Two or more | Drop it from the plan, keep it in the bank |

## Step 6. Plan the waves

- Group first wave questions that one page would answer well. Meaning decides, not shared words. Check each group with `fan-out-map`.
- Check whether a page exists. If so it is a rewrite, usually quicker than a new page.
- Set the pace by how many pages the team can finish to standard. A rushed page with no original fact adds nothing to what engines already have, so speed alone is no help.
- Recheck only after the engines have fetched the new pages, seen in server logs or in referrers.
- Read the first wave's result before starting the next, with the table at the end of `references/scoring-notes.md`. Use no fixed date.
- Regrade the whole list every quarter. Gaps close as others publish.

| Page | Questions it answers | New or rewrite | Fact it needs | Owner | Effort |
|---|---|---|---|---|---|

## Check your own grading

- Regrade three questions without looking at the first result. If two or more change, the signs were read too loosely.
- If everything is weak, you may be grading tone. Look for a missing fact in each.
- If everything is strong, try the constrained version of each question.
- If proof is high for every question, ask the owner to show the record behind two of them.
- Read the cited source for each weak answer. Sometimes the source is good and the engine used it badly. That gap is smaller than it looks.

## Look where a careless pass does not

- Confident answers that are wrong. They look strong. Check one fact in each.
- A good answer for another country.
- Answers built on a competitor's sales page. They read well and are not neutral.
- The second question. The first answer may be strong and the obvious follow up weak.
- Questions where every source is a forum thread. Real demand, no proper page.

## Ask only when it changes the work

- "What records do you have on these five?" Recommend quotes, job sheets and tickets. Without a reply, proof stays low.
- "Do you want more of this type of work?" Ask when fit is unclear and the gap is high.

## Done when

- Every question has a grade with quoted signs, or "not graded" with the prompt to run.
- One fact in each answer was checked against an official source.
- Every high proof names the fact.
- Each place in the order has a reason in words.
- The person's own labels appear unchanged.
- Each first wave question has a page, new or existing.

## Write up

**Answer first (two lines).** What to write first and why.

**Grades (table)**

| Question | Persona | Stage | Grade | Signs seen, quoted | Gap | Fit | Proof | Wave and why |
|---|---|---|---|---|---|---|---|---|

**First wave (table)**

| Question | Page | What engines say now | The fact this page adds | Effort | Expected effect |
|---|---|---|---|---|---|

**Waiting, and why (bullets).** One line each.

**Not graded and still open (bullets).** Prompts to run, proof to confirm.

## Illustration

*A bicycle shop selling Tuckaway folding bikes, an invented brand, with made up answers.*

| Question | Signs seen | Grade | Gap | Fit | Proof | Wave |
|---|---|---|---|---|---|---|
| QB. Will a Tuckaway fit under a train seat in rush hour? | "Folding bikes are compact", no size, no train | Weak | High | High | High, staff can measure the fold and photograph it on local trains | First wave |
| QC. When was Tuckaway founded? | None | Strong | Low | Low | Low | Waits |
| QA. Is a folding bike safe on wet hills? | Two engines disagree about brakes | Mixed | Middling | High | Middling, test rides, nothing recorded | Next |

- QB wins because the shop can create the missing fact in an afternoon.
- QA moves up if the shop writes down what it sees on test rides.
- The labels stay QA, QB and QC, although the order changed.

## Hand-offs

- First wave to `fan-out-map`, with the grades and the fact for each page.
- Existing pages to `answer-block-rewrite`.
- Low proof to `information-gain`.
- Wrong answers about the business itself to `ai-answer-correction`, which goes before any new page.
