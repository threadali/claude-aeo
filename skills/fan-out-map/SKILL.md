---
name: fan-out-map
description: Break one target question into the sub questions an AI engine may search for it (definitions, conditions, comparisons, constraints and steps), decide which belong on one page and which need their own page, and turn the result into headings. Use when asked for query fan-out, a fan-out map, sub queries for AI Mode or AI Overviews, how to cover a topic so AI cites it, what H2s an AEO article needs, or whether one question needs one article or several.
metadata:
  version: 2.0.0
---

# Fan-out map

Some AI engines do not search only the question they were given. Google describes [query fan-out](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) as a set of related queries the model generates at the same time to request more information. OpenAI says [ChatGPT search](https://help.openai.com/en/articles/9237897) rewrites a question into one or more targeted queries, and Microsoft says Copilot sends Bing a query it generated. Other engines do not describe the step on the pages we read. All were checked on 26 December 2026.

Our working idea is that a page can be cited for one of those narrower searches even when it does not rank for the main question. No engine promises that, and `citation-tracking` can test it. The map is useful either way, because the narrower questions are the ones a buyer has. Google also says that writing in a special way for AI is not needed, so write the sections for the reader.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Expand the question, read the live results and the pages that answer it now.
- Mark sub questions as keep, split, FAQ, link or drop, with a reason.

**Ask first**
- Folding an existing page into another, or splitting a page that already earns visits.
- Adding a sub question about something the business does not sell.

**Never**
- Present a guessed sub question as one an engine was seen running. Every row says how it is known.
- Drop a sub question because a keyword tool shows no volume. Long, specific questions often show none, and buyers ask them all the same.
- Group sub questions because they share words. Group them because one answer would serve both.
- Claim the list is the engine's own list. It changes by run, person, place and date.
- Pad the map to reach a count.

## Know the case first

| Case | What changes |
|---|---|
| Decision question ("is X right for me", price, trust) | Constraints and conditions carry most of the weight. Definitions are short or left out |
| Comparison question ("X or Y") | One sub question per attribute the buyer decides on, and one per buyer type |
| How to question | Steps lead. Add tools, time, cost, failure signs and when to call someone |
| Problem question ("why does my…") | Causes in order of likelihood, how to tell them apart, what to do now, when it is urgent |
| Definition question | Few sub questions. Often one page section, not a page |
| Local question | Place changes price, rules, climate or supply. A place name alone is not a constraint |
| Health, money, law or safety | Add who should not do this, and the official source, as required rows |
| Existing page | Map first, then mark what the page covers, so the result is a gap list instead of a new brief |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| The core question in the buyer's words | Yes | The root of the map | Take it from `question-research`, or draft it and say so |
| Persona and stage | Yes | Decides what belongs together | Infer from the constraint and mark it assumed |
| What the business sells and does not sell | Yes | Fit | Read the offer page |
| Live results for the question | Helps most | Observed sub questions and who answers them | "skipped: no live results", and every gap cell reads "not checked" |
| Search steps an assistant showed | Helps | The closest look at a real split | "skipped: no engine run" |
| Bing Webmaster Tools AI report, where the account shows it | Helps | Grounding queries that led to citations | "skipped: no Bing report" |
| Search Console queries for the page | Helps | Sub questions already half won | "skipped: no Search Console" |
| Support and sales questions | Helps | Constraints nobody else knows | "skipped: no inside source" |

**How sure is each row.** Tag every sub question with one of four sources, strongest first.

| Tag | Means |
|---|---|
| seen | An engine showed it as a search step or a follow up, or a grounding report listed it. Note the engine and date |
| search | People also ask, autocomplete, related searches or Search Console |
| buyer | Support, sales, reviews or a community thread |
| reasoned | You worked it out from the patterns. Useful, and labelled |

A map where every row is "reasoned" is a draft. Say so at the top.

## Step 1. Write the root

1. Write the core question exactly as the persona would ask an assistant, constraint included. "What solar battery size do I need for a 3 bedroom house in Arizona" keeps the house and the state.
2. Name the persona, the stage and the decision they face after reading.
3. Write the one sentence answer you expect the page to give. If you cannot, the question is too broad. Narrow it before you go on.
4. Check it is one question. "How much does it cost and is it worth it" is two roots.

## Step 2. Expand in five directions

Go through all five in order. The full list of patterns, with a prompt for each, is in `references/patterns.md`.

| Direction | Asks | Sign you missed something |
|---|---|---|
| Meaning | What is it, what does this term mean, how does it work | The other answers use a word the reader may not know |
| Conditions | When does it apply, when does it not, what changes the answer | Your answer needs the word "usually" and never says when not |
| Comparison | This or that, alternatives, doing nothing | No row mentions the option the buyer already has |
| Constraints | Budget, place, size, time, tools they own, rules, who it is not for | No row would change for a different buyer |
| Steps | What to do, in what order, how long, how to check it worked | The reader would know the answer and not the next move |

Then open `references/case-maps.md` and find the block for this kind of question. It lists the rows such a buyer nearly always needs, K1 to K47. Compare it with your map and add what is missing. Do this second, because a map that starts from the list comes out the same for every subject.

Then add two passes that most maps miss.

- **The next turn.** After reading your one sentence answer, what does the person ask next? Write the two likeliest follow ups.
- **The check.** What would a careful engine look up to verify the answer? Prices, a standard, a rule, a maker's limit, a date.

For one page, a map ideally holds 8 to 15 sub questions. Under 8 usually means a direction was skipped, or the question is a section and not a page. Over 15 usually means two stages are mixed. When the person wants a whole topic, build one map per root question, never one giant map.

## Step 3. Check it against reality

- Search the core question. Copy every People also ask line, then open two of them, because new ones load below.
- Read the related searches at the foot of the page.
- Ask the question in two assistants. Copy the search steps when they show them, the headings in the answer, and the suggested follow ups.
- Open the pages cited in the answer. Note which sub question each one was cited for. This is the most useful line in the whole exercise.
- Read the business's own tickets or sales notes for the same subject.
- Add what you missed, and retag rows that moved from "reasoned" to "seen" or "search".
- Write down place, language, device and date. The split changes with them.

`references/reading-results.md` says what each thing on a results page or in an answer tells you, which rows it makes, and eight questions (G1 to G8) to ask of every cited page.

If you have no live access, hand the person this list, keep the rows as "reasoned", and mark the gap column "not checked".

## Step 4. Merge and clean

| Situation | Do |
|---|---|
| Two rows would get the same answer | Merge. Keep the wording a buyer would use |
| Two rows share words and need different answers | Keep both. "Battery size" and "battery size in kilowatts or kilowatt hours" are different questions |
| A row needs two answers | Split it |
| A row is really the root in other words | Delete it, and use the wording in the opening answer |
| A row the business cannot answer truthfully | Keep it, mark "[fact needed]" and name who would know |

Worked pairs that look alike and are not, and pairs that look different and are the same, are in `references/reading-results.md`.

## Step 5. Grade who answers it now

Read the best page for each sub question, not just its title.

| Gap | Condition |
|---|---|
| Yes | No page answers it directly, or the answers are generic, outdated, contradictory or for another place |
| Partial | Answered, without the condition, the number or the constraint this buyer has |
| No | Answered directly, with proof, by a source the engine already cites |
| Not checked | Nobody looked |

Name the page that answers it, or write "no good answer". A gap you can fill with your own data is worth more than three gaps you can only fill with opinion, so note the fact you would add.

**Weight each row from 1 to 3.** Three means the core answer is wrong or useless without it. Two means a careful buyer would want it. One means nice to have.

## Step 6. One page or several

Decide row by row, then look at the total.

| Condition | Decision |
|---|---|
| Same persona, same stage, short answer | Keep, as an H2 |
| Answer fits in two to four sentences and stands alone | FAQ on this page |
| Different stage, for example "what is it" on a price page | Link to another page. Split if none exists |
| Different persona | Split |
| Needs more than about 1,500 words to answer properly | Split |
| The page would pass about 2,500 words with it, and it has weight 1 or 2 | Split, or move to FAQ |
| An existing page already answers it well | Link, and do not write it twice |
| Off topic for the business | Drop, with the reason |

**Then the page decision**

| What you see | Decide |
|---|---|
| One persona, one stage, most rows kept | One page |
| Rows fall into two or more clear stages | One page per stage, linked in the order a buyer moves |
| One split row has five or more follow ups of its own | It is a root. Give it its own map |
| Splits would leave pages with one short answer each | Bring them back as sections or FAQ. Thin pages lose |

The word figures are starting values, not limits. Meaning decides, length only warns.

## Step 7. Turn rows into headings

- Write each kept row as a question in buyer words, with the constraint inside. "How many kilowatt hours does a 3 bedroom Arizona home use overnight?" beats "Sizing considerations".
- Order by what the reader needs first. Usually the decision and its conditions, then comparison, then steps. Put meaning first only when the rest cannot be understood without it.
- Weight 3 rows go in the top half of the page.
- Use an H3 only when it cannot stand without its H2.
- Write the direct answer in one line under each heading, or "[fact needed]". A heading nobody can answer is not ready for a writer.
- No two headings on the site should ask the same thing. Search the site for each one.

## Step 8. Check the map

Save the map as CSV with the columns in the write up, then run this.

```
python "${CLAUDE_SKILL_DIR}/scripts/fanout_check.py" map.csv
```

It counts directions, tags, weights and decisions, finds near duplicate wording to look at, and lists empty cells. For an existing page, fill the `covered` column by reading the page, and the script adds weighted coverage. It never decides coverage from matching words, because a page can use every word and answer nothing.

Then read the map once against lines V1 to V18 in `references/reading-results.md`. The script finds empty cells. It cannot see a tag that is not honest or a constraint that changes nothing.

**Score the map**

| Category | Points | Full marks |
|---|---|---|
| All five directions used, or a reason given for one left out | 20 | Every direction, with at least one real constraint |
| Evidence | 20 | Half the rows or more are seen, search or buyer |
| Distinct rows | 15 | Every row needs its own answer |
| Gap grading | 15 | Every row names a page or says "no good answer" |
| Page decision | 15 | Reason given in terms of stage, persona or length |
| Headings | 15 | Every kept row is a question with a one line answer or a named missing fact |

Pass is 75 with nothing at zero. That line and the points are starting values you can change. A map built with no live access can reach 65 at most. That is honest, and it is a draft.

**Coverage of an existing page.** Weighted coverage is ideally 80 percent or more of the kept rows, and every weight 3 row is fully covered. Under 60 percent means rewrite from the map. Between the two, add the missing sections with `answer-block-rewrite`.

## Where careless maps go wrong

- They list synonyms of the root and call it fan-out.
- They leave out "do nothing" and "keep what I have", the most common real alternatives.
- They forget who the answer is not for.
- They treat a place name as the constraint, not what changes there.
- They mix a beginner's questions with a buyer's on one page.
- They copy People also ask lines that belong to another topic.
- They skip the currency, unit or year the buyer uses.
- They miss the wording an assistant uses in its answer, which is often the next person's question.

## Ask only when it changes the work

- "Who is this page for?" Only when two personas would need different answers. Recommend the one closest to buying.
- "Do you serve this place or case?" Only when a constraint row depends on it. Assume no until confirmed.
- "May I fold the old page into the new one?" Always ask. Recommend keeping the older address when it has visits or links.

## Done when

- The map has a root, a persona, a stage and a one sentence answer.
- Every row has a direction, a source tag, a weight, a gap grade and a decision.
- The script reports no empty cells, and each near duplicate pair was read and settled.
- The block for this kind of question was compared, and each row left out has a reason.
- Lines V1 to V18 all pass, or the fault is named under "Still open".
- Every page in the plan has a title, a core question and an H2 list, and no question appears on two pages.
- The unchecked parts are listed with what would settle them.

## Write up

**Decision line.** "One article, plus one split page for installation cost, because that row serves a later stage and needs its own prices."

**Map (table, also saved as `map.csv`)**

| id | sub_question | direction | stage | persona | source | weight | who_answers_now | gap | fact_we_add | decision | page | covered |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

Show the person the columns sub question, direction, stage, who answers it now, gap and decision. Keep the full set in the file.

**Pages (table)**

| Page | Core question | Persona and stage | Rows | New, update or link |
|---|---|---|---|---|

**Headings per page (list).** Title, then each H2 with its one line answer or "[fact needed]".

**Next actions (table)**

| No. | Action | Effort | Expected effect | Skill |
|---|---|---|---|---|

**Still open (bullets).** Facts needed and from whom, rows not checked.

## Illustration

*Quillstone Bricks, an invented toy brand. Gap cells are left unchecked because no live search was run.*

Root. "Are Quillstone sets a good gift for a 6 year old who has never built one". Persona, an aunt buying for a nephew. Stage, decision.

| Sub question | Direction | Source | Weight | Gap | Decision |
|---|---|---|---|---|---|
| What do the age numbers on a Quillstone box mean? | Meaning | reasoned | 3 | not checked | keep |
| When is a set marked 6+ too hard for a 6 year old? | Conditions | reasoned | 3 | not checked | keep |
| Are the larger Quillstone Junior bricks better at this age? | Comparison | reasoned | 3 | not checked | keep |
| Which is better for a first set, a loose brick box or a themed set? | Comparison | reasoned | 2 | not checked | keep |
| What can I get for a small gift budget? | Constraints | reasoned | 2 | not checked | keep |
| Is it safe if a toddler lives in the house? | Constraints | reasoned | 3 | not checked | keep |
| How long does a first set take to build? | Steps | reasoned | 1 | not checked | FAQ |
| How do we replace a lost piece? | Steps | reasoned | 1 | not checked | FAQ |
| Which sets are collectable for adults? | Comparison | reasoned | 1 | not checked | drop, another persona |

- **Decision.** One page. Every kept row serves the same buyer at the same stage, and none needs a long answer.
- **What makes it more than synonyms.** The toddler row changes the advice completely, because small parts are a choking risk, and it comes from the household and not from the product.
- **Status.** A draft at 65 or less until somebody checks live results.

## Hand-offs

- New page. `answer-first-writing`, with the heading list, the facts to add and `map.csv`.
- Existing page. `answer-block-rewrite`, with the uncovered rows.
- Rows marked FAQ. `faq-blocks`.
- Rows with "[fact needed]". `information-gain`.
- Comparison pages. `comparison-answers`.
- Many roots and no order. `answer-gap-grading` first.
