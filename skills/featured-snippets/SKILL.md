---
name: featured-snippets
description: Win or defend a Google featured snippet and People Also Ask answers for a query the page already ranks for, by reading the live result, matching the answer format (short paragraph, numbered steps, list or table), rewriting only the target section and saying when an AI Overview matters more. Use when asked to win a featured snippet, get position zero, the answer box or a People Also Ask spot, why a competitor holds the snippet, whether to answer with a paragraph, a list or a table, or how to write answers for voice search and voice assistants.
metadata:
  version: 2.0.0
---

# Featured snippets

A featured snippet is a short passage that Google shows above the normal results, taken from a page it already ranks. A clear block written for it may also be easier for AI engines to quote, which is a fair guess and not a proven link. So this is format work on one section, never a rewrite of the page.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Read results pages and the pages that hold the snippet.
- Draft one section, with its heading.

**Ask first**
- Editing a page that already holds a snippet for another query.
- Changing the order of a page that sells well.

**Never**
- Promise the snippet, a click rate or a date.
- Rebuild the live snippet from memory. What you did not see is "not checked", and what the person told you is "reported".
- Copy the holder's wording.
- Add markup to request a snippet. Google picks visible text.
- Change two sections at once, or nothing can be learned from the result.

## Know the case first

| Case | Do |
|---|---|
| A competitor holds it, our page is on page one | Full method |
| Our page holds it | Defend. Go to the section on that |
| No snippet shows, our page is on page one | Improve the block anyway, and lower expectations. Google may not show one here |
| Our page is on page two or lower | Say it needs ranking work first, and stop |
| An AI Overview fills the top | Same block, different goal. Report it as answer quality |
| The query wants a tool, map, product grid or video | Skip. A text answer does not win here |
| Two of our pages rank | Pick one, or both get weaker |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Query and our page | Yes | The target | Find candidates with step 1 |
| Live result, seen or on a screenshot | Yes for a full answer | Holder, shape, length | "not checked". Work from the query type and say so |
| Position | Yes | Whether it can win | Ask, or use Search Console |
| Search Console queries export | Helps | Candidates and a before figure | "skipped: no Search Console" |
| Place and device of the searcher | Helps | Snippets differ by both | State the assumption |

## Step 1. Choose the query

```
python "${CLAUDE_SKILL_DIR}/scripts/snippet_candidates.py" Queries.csv --brand "<brand>"
```

It lists question queries on the first page and guesses a shape. Search the top ten by hand, then choose with this.

| Condition | Priority |
|---|---|
| Snippet is live, held by a weaker or off topic page, we sit in the first five | First |
| Snippet is live, held by a strong exact answer | Second. Needs a better fact, not only a better format |
| No snippet, clear question, first five | Third |
| Snippet is live and answers the query completely, so few people click | Do it for being known, not for visits |

## Step 2. Read the live result

Write down each line. "Not checked" is a valid entry.

- Date, place, device, language, signed in or not.
- Whether a snippet shows, and who holds it.
- Shape. Paragraph, numbered, bulleted, table or video.
- Exact text and its word count, or number of items and whether the list is cut off with "More items".
- The heading above the passage on the holder's page.
- Whether the image comes from the same page.
- People also ask lines below it. Open two, since more load.
- Whether an AI Overview, shopping box or map sits above, and whether it cites us.
- Repeat on another day. Snippets can change hands.

Lines R1 to R9 in `references/shape-checks.md` catch the usual reading mistakes, such as taking a panel for a snippet or editing a page that is not the one that ranks.

Then open the holder's page and look for what may explain it.

| Look at | Notes |
|---|---|
| Where the passage sits | Directly under a matching heading, or deep in text |
| Match to the query | Same question or a near one |
| Weak point | Old figure, missing step, wrong country, vague |

## Step 3. Match the shape to the question

| The question asks | Shape | What it needs |
|---|---|---|
| What it is, why, who, when, whether | A short paragraph | Answer in sentence one. Subject named. Usually 40 to 60 words, ideally close to the live one |
| How to do it | Numbered steps | Each starts with a verb. One action each. Real `ol` list, or step headings in order |
| Which kinds, what to include | Bulleted list | Short parallel items, with a sentence that introduces them |
| One thing against another, prices, sizes | Small table | Real HTML table, header row, two to four columns, short cells |
| How much, how long | Paragraph with the range first, then a table when there are cases | Unit, place and date |

A live snippet is the best guide we have. It shows what Google accepts for that query today, so stay close to its shape and length. Then run the lines for that shape in `references/shape-checks.md`, P for a paragraph, S for steps, L for a list and T for a table.

## Step 4. Find the gap on our page

| Fault | Sign | Fix |
|---|---|---|
| Buried | The answer starts after the first paragraph under the heading | Move it up |
| Wrong shape | Steps written as prose | Change the shape |
| Spread out | You need three paragraphs to get the answer | Gather it into one block |
| No matching heading | The question is nowhere on the page | Add it as a heading |
| Leans on the text above | Opens with "this" or "it" | Name the subject |
| Too long | Far longer than the live one | Cut to the answer, move the rest below |
| Not in the raw HTML | Loaded by a tab or script | Print it in the page |
| Blocked | `nosnippet`, a small `max-snippet`, or `data-nosnippet` on the block | Remove it |
| Weak facts | The holder has a newer or more exact figure | Get a better one, with source |

## Step 5. Rewrite only that section

1. **Heading.** The question in the searcher's words. An H2, or an H3 under a fitting H2.
2. **Answer block.** Directly under the heading. No image, advert or intro between them.
3. **More.** The longer explanation, exceptions, tips.
4. **Place.** Near the top of the page when the query is the page's main question.
5. **Rest of the page.** Untouched, so the result can be traced to this one change.

**Checks on the block**
- It is right when read alone.
- It answers the query, not a neighbour of it.
- For steps, the count is honest. Do not split actions to get a "More items" link.
- For a list, items are parallel and in a useful order.
- For a table, the most wanted column is second, right after the name.
- It holds the limit that keeps it true, in the same block.
- No brand name unless the query has it.

## Step 6. Use the People also ask lines

| Line | Do |
|---|---|
| Fits this page and this reader | Own question heading and direct answer |
| Fits, tiny answer | `faq-blocks` |
| Another topic or stage | `fan-out-map` |
| Already answered on another page of ours | Link to it |

## Step 7. Spoken answers

A voice assistant usually reads one answer aloud, so we write a paragraph for it. Where that answer comes from differs by assistant and is not always shown.
- Sayable in one breath, ideally under about 30 words for the first sentence.
- No brackets, symbols or lists inside it.
- Units written the way people say them.
- Read it aloud once. If you stumble, rewrite.

## Defending a snippet we hold

- Save the exact block, its heading and the date.
- Mark the section "do not edit without checking" in the page notes.
- When facts change, change the figure only, and keep the shape and length.
- Keep the heading and its `id`.
- When it is lost, work through lines V1 to V7 in `references/shape-checks.md`. Restore only if our own edit came just before the loss.

## Score the block

| Category | Points |
|---|---|
| Matches the query and heading | 25 |
| Right shape, close to the live length | 25 |
| Right when read alone | 20 |
| Facts as good as or better than the holder's | 20 |
| In the raw HTML, no blocking control | 10 |

Pass is 80 as a starting value you can change. With the live result not checked, "right shape" earns 15 at most.

## Look where a careless pass does not

- The second heading on the page that asks nearly the same thing.
- Mobile. The snippet can differ, and the block may be folded away.
- A table of contents that repeats the question above the real section.
- The meta description. It can show in the normal result while the snippet uses page text.
- A competitor in another country winning on units your readers use too.
- An AI Overview that already quotes our page. Then rewrite with care, or not at all.

## Ask only when it changes the work

- "Can you send a screenshot of the result from where your customers are?" Recommend phone, signed out. Without it, mark the live result as reported or not checked and go on.
- "Is this section used in adverts or support replies?" Only when it will move.

## Done when

- The live result is recorded with date and place, or marked not checked.
- One section changed, and the rest of the page is identical.
- The block passes the checks and scores 80 or more.
- Lines Z1 to Z6 of `references/shape-checks.md` passed, with the old section saved for a rollback.
- Recheck days are set.

## Recheck

- Ask Google to recrawl the page, and wait until Search Console shows a new crawl date.
- Search on at least two different days after that, same place and device.
- Log query, holder, our position, date.
- Compare clicks for the page over a few weeks, not days. A snippet can lower clicks when it answers fully.
- If rankings or conversions fall and stay down, put the old section back.
- No win after a fair wait. Try one other shape once. After that, move on.

## Write up

**Current state (table)**

| Query | Our position | Holder | Shape | Length | AI Overview | Seen by, date, place |
|---|---|---|---|---|---|---|

**The gap (one or two bullets).** With our present text quoted.

**The rewrite.** Heading, answer block with its word count beside the live one's, follow up paragraph, and exactly where it goes.

**People also ask (table).** Line, where it goes.

**What it is worth (one line).** Snippet, or answer quality when an AI Overview leads.

**Recheck plan and still open (bullets).**

## Illustration

*Query "how to clean a cast iron skillet", for an invented cookware shop. The live result was not checked.*

Our text now. "Cast iron is wonderful to cook with. Over the years we have learned many tricks, and drying is something people forget, along with a little oil."

- Buried, wrong shape, no order.

Heading. "How do you clean a cast iron skillet?" Answer block.

1. Wash the warm pan with a brush and a little mild soap.
2. Scrub stuck food with coarse salt or simmer some water in it.
3. Dry it completely over low heat.
4. Rub on a very thin layer of cooking oil.
5. Wipe off the extra oil and let it cool.

- Five steps because there are five actions. Shape chosen from the query type, so the score for shape stops at 15 until someone reads the live result.
- "Never use soap" is a common claim, and the steps above go against it. Check the maker's care page before publishing.

## Hand-offs

- `answer-block-rewrite` when more than this section fails.
- `ai-visibility-baseline` when an AI Overview leads the result.
- `citation-tracking` for the log of dates.
