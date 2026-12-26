---
name: comparison-answers
description: Build comparison, versus, alternatives and best for pages that AI engines can quote fairly, with a clear verdict per use case, a comparison table of real attributes, honest limits of the client's own product and sources for every competitor claim. Use when asked to write an X vs Y page, an alternatives to a competitor page, a best tools for a use case list, get cited when ChatGPT or Perplexity compares products, or win AI answers for comparison and decision stage questions.
metadata:
  version: 2.0.0
---

# Comparison answers

Comparison questions are where many buyers decide, and assistants often answer them with lists and tables. We build a page with a fair verdict for each use case, a clean table and sources, because it helps the reader and gives an engine something it can quote. That it will be quoted is something to test, not a promise.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Read competitors' public pages, documentation, price pages and public reviews.
- Draft the page, the fact sheet and the verdicts.

**Ask first**
- Publishing any page that names a competitor. The owner decides, and may want legal advice.
- Using a competitor's logo or screenshots.
- Stating a limit of the client's product that is not public yet.

**Never**
- Publish a claim about a competitor that has no source. It is a trust problem and can be a legal one. Leave it out and say why.
- Use "terrible", "scam", "hidden fees" or similar. State the fact and let the reader judge.
- Hide that the page belongs to one of the options.
- Sign up under a false name to look inside a rival's product.
- Invent a test, a score or a reviewer.
- Mark up self written ratings as reviews.

## Know the case first

| Type | Reader has | Page must do | Options shown |
|---|---|---|---|
| Versus (A or B) | A shortlist of two | Say who fits which, in the first lines | Two, plus "neither" when true |
| Alternatives (instead of A) | A reason to leave A | Group options by that reason | Ideally four to eight, ours included and labelled |
| Best for (use case) | A need, no names | Explain how options were chosen, then rank by need | Ideally five to ten |
| Us against them | Nearly ready | Show the trade off plainly | Two |
| Type against type | No brands yet | Compare approaches, no brand push | Two to four |

One page per type and use case. "Alternatives to A" and "A or us" serve different readers. `references/page-plans.md` has the order of sections for each type, the angle when the rival is stronger, and what to do when a rival writes to you.

**Should the page exist?**

| Condition | Do |
|---|---|
| Buyers ask it, in sales calls or live results | Write it |
| Nobody compares the two | Skip |
| The client loses on every point that matters to this reader | Write it for the reader who fits, or skip |
| The rival is far smaller | Skip. You would only introduce them |
| Facts cannot be confirmed for most attributes | Wait, or cover fewer attributes |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| The question and buyer | Yes | Attributes that matter | `fan-out-map` |
| Client's facts, limits and price | Yes | An honest column | Ask. Never guess the client's own limits |
| Competitors' current public pages | Yes | Their column | "not confirmed" |
| Reviews of both, last 12 months or so | Helps | Real strengths and complaints | "skipped: no recent reviews" |
| Reasons for won and lost deals | Helps most | The deciding attribute | "skipped: no sales notes" |
| What engines answer today | Helps | Which attributes they compare | "skipped: no engine run" |

**Order of trust for a competitor fact.** Their price page or documentation today, then their terms, then their release notes, then a dated independent test, then many reviews saying the same thing. A sales rep's memory is a lead to check, not a source. When their own pages disagree, quote both or leave it out.

## Step 1. Choose attributes buyers decide on

Aim for 6 to 10. Take them from sales notes, reviews and the map, never from the client's feature list.

| Usually decides | Ask |
|---|---|
| Who it suits, and who it does not | Size, skill, sector |
| Price model and starting price | Per user, per use, one off, minimum term |
| What the first price leaves out | Set up, add ons, limits |
| Time to a working result | Days, and who does the work |
| The hard limit | Volume, places, platforms |
| Works with what they have | Exact names |
| Support | Hours, channel, language |
| Leaving | Export, notice, refunds |
| Rules | Certifications, data location |

- At least two attributes where a rival is better. If you find none, you have not looked.
- Values that can be checked. "Up to 10 users" and not "scales well".
- Same unit and same plan level in every column.

## Step 2. Fill the fact sheet

```
python "${CLAUDE_SKILL_DIR}/scripts/facts_check.py" --template > facts.csv
python "${CLAUDE_SKILL_DIR}/scripts/facts_check.py" facts.csv --own "<Product>" --table
```

One row per option and attribute, with value, source address, type of source, the date you looked, and status.

| Status | Use it |
|---|---|
| confirmed | Seen on a source you can link to |
| owner said | The client's own fact |
| not confirmed | Shown as "not confirmed" or left out |

Check every row with lines F1 to F11 and O1 to O4 in `references/fact-checks.md`. The commonest faults are unequal plan levels (F3) and an absence nobody proved (F4).

- Save a copy or screenshot of each price page. They change without notice.
- Note country and currency. Prices differ by place.
- Review themes count only when several recent reviews agree. Write "several reviewers on [site] mention", and link.
- Check that a named rival still exists under that name.

## Step 3. Write the verdict first

One or two sentences at the top that say which option fits which buyer.

"Choose [A] if you [need]. Choose [B] if you [other need]."

| Good verdict | Weak verdict |
|---|---|
| Splits by a real need | "Both are great options" |
| Names the case against the client | "We are the better choice" |
| Right when quoted alone | Needs the table to make sense |
| Would survive the rival reading it | Would start an argument you cannot win |

Then one line of disclosure. "[Client] makes [product], so check the sources below the table."

## Step 4. Build the table

- Real HTML table. Options as columns, attributes as rows. On phones it scrolls sideways or stacks, and every cell keeps its label.
- Most decisive attribute first, not the one the client wins.
- Short cells with units. "From 20 dollars per user a month, billed yearly".
- "No" is written as "No". A cross icon with no text beside it says nothing in plain text or to a screen reader.
- "Not confirmed" where it is not.
- Under the table, "Checked on [date]", with links to sources.

## Step 5. Write a section per option

Each has the same four parts and about the same length, the client's product included.

1. Heading as a question. "Who is [option] best for?"
2. Who it suits, in one sentence.
3. Where it is strong, with a fact.
4. Where it falls short, with a fact.

For the client's product, the "falls short" line names a real limit, such as a missing mobile app, and says who should pick something else.

For "best for" lists, add a short method. How options were found, what was required, what was tested by hand and what was not. If nothing was tested, say the page compares published information.

## Step 6. Close the gaps buyers still have

- Switching. What moves, what does not, how long.
- True first year cost for one typical buyer, with the sum shown.
- FAQ with `faq-blocks`. Price, switching, "is [option] still a good choice".
- One factual link to the client's page. No pop up over the table.

## Step 7. Test it for fairness

- **Swap test.** Exchange the names. Would the text still seem fair to the client?
- **Rival test.** Could the rival's lawyer point to a false line? Remove it.
- **Leaver test.** Would someone who should choose the rival be told so within ten seconds?
- **Date test.** Does every price show when it was checked?
- **Alone test.** Is each section right when quoted alone, limit included?

Then run lines T1 to T8 on the table, W1 to W8 on the text and P1 to P6 on the live page.

## Score the page

| Category | Points | Full marks |
|---|---|---|
| Verdict | 20 | Splits by need, quotable |
| Sources and dates | 25 | Every competitor fact |
| Attributes | 15 | What buyers decide on, same units |
| Own limits | 15 | Two real ones, near the top |
| Balance | 15 | Same depth and tone per option |
| Format | 10 | Real table, disclosure, question headings |

Pass is 80 as a starting value you can change, and "sources and dates" must be at least 20. An unsourced negative claim fails the page whatever the total.

## Look where a careless pass does not

- Title tag and meta description that promise "the best" while the page is fair.
- Alt text and image captions with old prices.
- Comparison charts pasted as pictures.
- Old versus pages on the same site saying something else.
- The rival's new name or owner.
- Free plan limits, which change more often than prices.
- Schema that marks up our own opinion as a rating.

## Ask only when it changes the work

- "What do customers pick the other one for?" Recommend asking sales. It gives the limits section.
- "May we name them?" Recommend yes for facts, no for logos. Assume the draft stays private until answered.
- "Which plan should we compare?" Recommend the one most customers buy.

## Done when

- The script reports no empty cell, no unsourced competitor fact and no check older than 90 days.
- The verdict names a case for each option.
- Two limits of the client's product are on the page.
- All five fairness tests pass on the final text, and each line of `references/fact-checks.md` is marked.
- A recheck date about three months ahead has an owner.

## Write up

1. **The page.** Verdict, disclosure, table, sections, FAQ.
2. **Fact sheet (table, also `facts.csv`)**

   | Option | Attribute | Value | Source | Checked on | Status |
   |---|---|---|---|---|---|

3. **Claims left out (bullets).** Each with the reason and the source that would allow it.
4. **Score (table).**
5. **Still open (bullets).** Facts from the client, legal check, permission to publish.

## Illustration

*Deskline and Perchat, two invented chat tools. Deskline comes with an office suite. Prices are left as slots.*

- **Verdict.** "Choose Deskline if your company already pays for its office suite, because chat and meetings sit beside the files you use. Choose Perchat if you work with many outside tools and want channels that are easy to organise and search."
- **Attributes.** Comes with a suite you may already own. Price for 20 people if bought alone. Connects to your other tools. Works with people outside the company.
- **Row.** Starting price. Perchat, [price from its price page, date]. Deskline, [price from its price page, date, and whether the suite includes it in your country].
- **Left out.** "Deskline is slow." An opinion with no dated test behind it. It could return as "several recent reviewers mention speed on older laptops", with links, if that is what the reviews say.
- **Limit for each.** Perchat is an extra bill for a company that already has the suite. Deskline has less to offer a team that does not keep its files there.

## Hand-offs

- `aeo-schema` for markup without self written ratings.
- `brand-mentions` for the independent lists that already rank for the question.
- `citation-tracking` with the comparison question ids.
- `ai-answer-correction` when an engine repeats a wrong fact about the client in comparisons.
