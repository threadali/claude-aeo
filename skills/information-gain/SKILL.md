---
name: information-gain
description: Find and package facts only this business has, such as its own data, customer results, local prices and practitioner detail, into a library of citable stats and claims that AI engines cannot get anywhere else. Use when asked how to give AI a reason to cite a brand, add original research or proprietary data to content, build a citable stat library, find information gain for an article, write a data study or benchmark, or make content stand out from what ChatGPT already knows.
metadata:
  version: 2.0.0
---

# Information gain

General advice is on a thousand pages, so nobody needs yours for it. A fact found nowhere else gives a reader, a journalist or an engine a reason to name you. Whether an engine acts on that reason has to be tested. A business sits on such facts in its jobs, tickets, quotes and results. This skill digs them out and makes each one easy to quote and hard to doubt.

There is early research behind this. Aggarwal and colleagues ([Generative Engine Optimization](https://arxiv.org/abs/2311.09735), a KDD 2024 paper) tested page changes in their own benchmark, and adding statistics, quotations and cited sources were among the changes that raised visibility most, while keyword stuffing scored below the unchanged page on their main measure. It was one test setup, so treat it as a direction and not a forecast.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Suggest which records could hold a fact, and how to count them.
- Count an export the person provides, and draft quotes from the result.

**Ask first**
- Access to records with personal data. Ask for an export with names, contacts and ids removed.
- Naming a customer, showing their photo or using their words.
- Publishing a figure that reveals margins, volumes or a weakness. The owner may not have thought about it.

**Never**
- Invent, round up or blend numbers. A made up figure spreads, cannot be defended and costs the trust the page was built for.
- Report a sample as if it were a whole market. "Of the hoods we cleaned" is not "of restaurants".
- Hide the count behind a percentage when the sample is small.
- Drop results that do not suit the story.
- Quote a figure from a blog without reaching the original.

## Know the case first

| Case | Likeliest facts | Watch for |
|---|---|---|
| Trades and local services | Real prices by job, fault frequency, seasonal patterns, time on site | Prices need a month and an area |
| SaaS | Time to first result, feature use, common setup mistakes, response times | Users' privacy, and heavy users skewing averages |
| Shop or brand | Return reasons, measured size and weight, wear tests, compatibility | Test conditions must be stated |
| Professional services | Cycle times, common errors, fee ranges, outcomes | Confidentiality and professional rules |
| Publisher | Surveys, price tracking, document analysis | How people were recruited |
| New business | Tests you can run this month, expert detail, mystery shopping | Few records. Do not stretch them |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| List of records the business keeps | Yes | Where to dig | Ask with the list in step 1 |
| An export or a count | For figures | The number | Leave "[fact needed]" and give the counting rule |
| Twenty minutes with the person who does the work | Yes | Detail that is in no record | Send the five questions in writing |
| Target questions | Helps | Which facts matter | Take from `answer-gap-grading` |
| The top pages today | Helps | What is already known | "skipped: no live results" |

A general remark from the client can prove what the product does. It cannot prove results, health, safety or legal claims, so those need a record or an official source. When a record and a person's memory disagree, count the record and ask what explains the difference. The explanation is often the better fact.

## Step 1. List what the business records

| Record | Questions it can answer |
|---|---|
| Quotes and invoices | What it really costs, by size, place and month |
| Job sheets | How long it takes, what is found, how often |
| Tickets and call logs | What goes wrong first, what confuses people |
| Returns and refunds | Why people regret it |
| Product usage | What people really use, and in what order |
| Appointments | Lead times, busy seasons, no shows |
| Before and after records | Size of the change, and how long it took |
| Inspection or test results | Share that pass or fail |
| Surveys and feedback | What people wanted and did not get |
| Photos | Wear, damage, scale, technique |

## Step 2. Ask the five questions

1. What do we see most often that people get wrong?
2. What does it really cost or take here, in this place, at this size?
3. What happened to customers, in numbers, over what time?
4. What do we know from doing the work that guides skip?
5. What follow up question do the top pages leave open?

Follow each answer with "how do you know", "how often" and "when is that not true". The third gives the limit you need later.

When the owner says "we have no data", show the first table in `references/dig-checks.md`. It lists 15 facts by kind of business, where each one is, and how long it takes. The same file has more questions for the person who does the work.

## Step 3. Choose which facts to chase

| Test | Yes means |
|---|---|
| Does it answer a question buyers ask? | Chase it |
| Is it missing from the top pages and the AI answers? | Chase it first |
| Could a competitor say the same tomorrow? | Weaker. Look for a more specific version |
| Can it be counted in under a day? | Do it now |
| Would the owner be happy to defend it in public? | If not, leave it |

## Step 4. Count it properly

Write the rule before you count, so the result cannot shape it.

- **What counts.** One plain sentence, such as "a hood is overdue when the grease depth passes the limit for its cooking volume".
- **Which records.** All of them in the period, or a random pick. Never the ones that come to mind.
- **Period.** From and to dates. Full years avoid seasonal bias.
- **Left out.** How many records were dropped, and why.
- **Doubles.** Repeat visits and test accounts removed.
- **Who counted, and when.**

Run lines C1 to C7 of `references/dig-checks.md` before, D1 to D5 during and E1 to E8 after the count. F1 to F5 are for figures taken from other people.

| Sample | How to say it |
|---|---|
| Under 10 | A story, with no percentage |
| 10 to 29 | A count, "7 of 22 jobs" |
| 30 to 99 | A percentage with the sample beside it, not split into groups |
| 100 or more | Percentage with sample and period |

Use the middle value (median) for prices and times, because one odd job bends an average. Give the usual range too.

```
python "${CLAUDE_SKILL_DIR}/scripts/stat_check.py" --share <count> <sample>
python "${CLAUDE_SKILL_DIR}/scripts/stat_check.py" stats.csv
```

The script recomputes shares, shows the likely range and lists what is missing. It cannot see bias. Ask yourself who is not in the records. A repair firm sees broken boilers, so its data says nothing about how many boilers break.

## Step 5. Write the quotable line

| Part | Example shape |
|---|---|
| Sample and period first | "Of [sample] [things] we [action] in [period]," |
| The finding | "[share] were [condition]" |
| What it means | "which is why [advice]." |
| Attribution line | "[Brand] analysis of [sample], [period]." |

- One figure per sentence.
- The same figure in the same words everywhere.
- State what it does not show, in the next sentence.
- No "shocking" or "surprising". The number does that.

**When there is no number.** Practitioner detail is original too. Make it precise.

| Vague | Precise |
|---|---|
| "Preparation is key" | "We measure moisture in three places before laying the floor, because the middle of the room dries last" |
| "Results take time" | "Most clients see the first change after the second billing cycle, since the first still runs on old settings" (use only if true) |

## Step 6. Choose the format

| What you have | Make |
|---|---|
| One fact | Put it in the page that answers its question, in the first half |
| Two to four facts on one theme | One strong section with a table |
| Five or more on one theme, with a sample that holds up | A data study page with chart, method and a summary others can cite |
| A fact that changes each month or year | A tracker page on one address, updated on a date |
| A customer story with figures | A case study, with written permission |
| Expert detail | A named quote or an "in practice" paragraph |

The study outline is in `references/stat-library.md`.

## Step 7. Store and reuse

Add each approved fact to the library. Writers paste the wording and do not paraphrase. Review every six months. Mark old rows retired with a date, and never delete them, because old pages may still quote them.

## Judge each fact

Use a fact when all of these are true. When one is missing, name it and keep digging.

- **New.** The pages already out there do not say it. A known point in new words is not new.
- **Useful.** It changes what a buyer would do.
- **Sound.** Sample, period, counting rule and bias were considered. Expert detail is labelled an observation instead.
- **Quotable.** One sentence is right alone.
- **Safe.** No personal data, and the owner agrees.

## Look where a careless pass does not

- Spreadsheets one person keeps for themselves.
- The reason field on refunds, usually free text.
- Photos on phones.
- Quotes that were refused, which show the price people would not pay.
- Questions asked in training new staff.
- Work turned away, and why.
- A public register or open data set nobody in the field has counted yet.

## Ask only when it changes the work

- "Which of these records can you export?" Recommend quotes from the last full year.
- "May we publish this figure?" Always, once per fact.
- "May we name this customer?" Recommend no name, and a plain description.

## Done when

- Every fact has count, sample, dates, rule and attribution, or is labelled an observation.
- The script finds no mismatch between quote and numbers.
- No fault from lines C1 to G4 is open, and the fact was searched for to see whether it is new.
- No person or customer can be identified without written consent.
- Each of the top three facts has a page and a position on it.
- The owner approved the exact wording.

## Write up

**Best facts (two or three lines).** Each as it should be quoted.

**Library (table, also `stats.csv`)**

| Id | Quote | Source inside | Sample | Period | How counted | Attribution | Answers which question | Used on |
|---|---|---|---|---|---|---|---|---|

**Where they go (table)**

| Fact | Page | Section | New page or edit | Effort | Expected effect |
|---|---|---|---|---|---|

**To dig next (bullets).** Record, question, counting rule, who can export it.

**Left out, and why (bullets).** Including any figure that was asked for and cannot be supported.

## Illustration

*A repair shop that works on Dovecote stand mixers, an invented brand. Every number is illustrative.*

- **Record.** Job sheets, all mixer repairs in one full year.
- **Question.** "Is it worth repairing an old stand mixer".
- **Rule.** A repair counts as "worn gear" when the worm gear was replaced and nothing else.
- **Count.** 58 of 140 repairs (illustrative). The script gives 41 percent, likely range 34 to 50 percent.
- **Quote.** "Of 140 Dovecote mixers we repaired in 2025, 58 needed only a new worm gear." (illustrative)
- **Next sentence.** "These are mixers that came in for repair, so this does not tell you how many mixers fail."
- **Not allowed.** "41 percent of Dovecote mixers have gear problems". The shop only sees broken ones.

## Hand-offs

- `answer-first-writing` or `answer-block-rewrite` with the fact and its place.
- `aeo-schema` for a study, with author, dates and method.
- `brand-mentions` with one fact journalists can use.
- `answer-gap-grading` to raise the proof of a waiting question.
