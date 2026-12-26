---
name: answer-block-rewrite
description: Rewrite existing pages section by section so AI engines can lift clean answers from them, moving the answer to the top, turning label headings into questions, removing cross references, adding specific claims and keeping the URL. Use when asked to optimise an existing page for AI Overviews, ChatGPT or Perplexity citations, make content more extractable, fix a page that ranks but is never cited, refresh an article for AEO or GEO, or recover a citation a competitor took.
metadata:
  version: 2.0.0
---

# Answer block rewrite

Most sites already have pages that rank and never get cited. The facts are there, buried under warm up lines and label headings. Rewrite the failing sections in place and keep the URL, because a new URL starts from nothing.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Reorder, tighten and retitle sections in a draft.
- Turn existing facts into direct answers, tables or steps.

**Ask first**
- Removing a section, a claim or a link somebody may rely on.
- Changing the title tag of a page that brings in good traffic.
- Changing legal, medical, price or guarantee wording.
- A new address, a redirect or a merge.

**Never**
- Rewrite sections that already pass. Every needless change hides what worked.
- Lose a fact. List each fact on the page before you start, and account for all of them after.
- Invent the missing number. Mark it "[fact needed]" and say who would know.
- Change the updated date when only the wording changed.
- Publish. The person applies the draft.

## Know the case first

| Case | Do |
|---|---|
| Ranks in the first two pages of results, never cited | This skill, in full |
| Ranks nowhere, or is not indexed | Stop. SEO and access come first, with `ai-crawler-access` |
| Lost a citation to one page | Start at step 2 with that page, then fix the one cause |
| Holds a featured snippet | Leave that block alone. Work around it, and see `featured-snippets` |
| More than half the sections fail | Rebuild from a map with `answer-first-writing`, on the same address |
| Two pages answer the same question | Choose one owner first, or you will improve both and split the result |
| Facts are out of date | Correct facts first, structure second |

**Same address or new one**

| Condition | Decision |
|---|---|
| Same question, same reader, same intent | Update in place |
| The page targeted the wrong intent and earns nothing | New angle on the same address, with the owner's yes |
| The question belongs to another reader or stage | New page, linked from this one |
| The address holds a year or a wrong product name | Keep it unless it misleads. If it must change, redirect permanently and update internal links |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| The page, as HTML or text | Yes | The work | Ask for a paste |
| Target question | Yes | The test | Take the query with most impressions, or ask |
| Passages cited today | Helps most | What you must beat | "skipped: no engine run". Give the prompts |
| Search Console queries for the page | Helps | Wording, and which sections already earn | "skipped: no Search Console" |
| Owner facts | Helps | Specific claims | "[fact needed]" |

Facts already on the page can be wrong. When a figure on the page differs from the price list or another page, stop and ask which is right.

## Step 1. Keep a safe copy

1. Save the current HTML and text, with the date.
2. Save title, description, updated date, markup and internal links in and out.
3. Note position, clicks and citations today, or "not checked".
4. List every fact, number, link and image. This is the list you check against at the end. The layout is in `references/publish-and-recover.md`.
5. Note which blocks are shared with other pages, and whether a second copy exists for phones.

**Which pages to take first, when there are many**

| Condition | Order |
|---|---|
| Near a sale, ranks in the first two pages of results, not cited | First |
| Holds a wrong fact that engines repeat | First, as a correction |
| Many pages with one template fault | One fix in the template, then look again |
| Informational, ranks well, not cited | Second |
| Ranks low and has no links or visits | Last. A rewrite alone seldom rescues it |

## Step 2. Read what gets cited now

Ask the target question in two engines, and open the passages they quote. For each, write down these.
- The exact quoted lines and where they sit on that page.
- Shape, whether paragraph, list, table or steps.
- The angle it covers and its date.
- What it leaves out.

The gap none of them covers is the section you will add. If you cannot run the engines, use the top three search results, and say so.

## Step 3. Test every section

```
python "${CLAUDE_SKILL_DIR}/../aeo-audit/scripts/page_facts.py" page.html
```

The script flags suspects. You decide by reading. Split at each heading and run seven tests.

| Test | Pass | Fail looks like |
|---|---|---|
| 1. Answers first | The first sentence answers the heading | A welcome, a history, a definition nobody asked for |
| 2. Heading is a question | In the buyer's words, with their constraint | "Our Thoughts", "Overview", "Benefits" |
| 3. Stands alone | Clear with everything above hidden | "As mentioned above", "it", "these" |
| 4. Specific | A number, threshold, time or named source | "Can vary", "many experts" |
| 5. Has a limit | Says when it does not apply | True for everyone, so useful to no one |
| 6. Right size | One question, ideally under about 250 words | Two topics under one heading |
| 7. Still true | Facts current and equal to the rest of the site | Old price, retired product, dead link |

When a section fails and the reason is not clear, look up its kind in `references/section-faults.md`. Lines N1 to N37 name the usual fault in introductions, definitions, costs, steps, comparisons, benefits, FAQs, proof and conclusions, with the smallest fix for each.

**When tests pull against each other**

| Conflict | Settle it by |
|---|---|
| A short answer leaves out a safety condition | The condition stays, even if the sentence gets longer |
| Standing alone means repeating a name three times | Name it in the first two sentences, then write normally |
| The buyer's word is less exact than the trade's | Buyer's word in the heading, exact word in the answer |
| The best answer sentence is the owner's favourite line, further down | Move it. Do not write a second one |
| The script flags a section that reads well | Your reading wins. Write down why |

**Decide per section**

| Result | Do |
|---|---|
| All pass | Leave it exactly as it is |
| Only test 2 or 3 fails | Light edit, change those words only |
| Test 1 fails and the answer is further down | Move it up, then close the gap it leaves |
| Test 1 fails and no answer exists | Write it, or mark "[fact needed]" |
| Test 6 fails | Split into two headings |
| Test 7 fails | Correct before anything else |
| Fails four or more and nobody asks the question | Propose removal, and wait for a yes |

## Step 4. Rewrite the failing sections

Work through these moves in order, and stop when the section passes.

1. **Lift.** Find the best answer sentence in the section and put it first.
2. **Name.** Replace pronouns with the subject's name in the first two sentences.
3. **Bind.** Put the condition in the same sentence as the claim.
4. **Ask.** Turn the heading into the question the section now answers.
5. **Prove.** Add the number, threshold or source, or a visible "[fact needed]".
6. **Limit.** Say when the answer is different.
7. **Cut.** Remove warm ups, repeats and calls to action in the middle of an answer.
8. **Shape.** Sequence becomes steps, attributes become a table, the rest stays prose.

| Typical line | Move | Result |
|---|---|---|
| "Many homeowners wonder about this." | Cut | Gone |
| "It can be fine if you are careful." | Name, bind, prove | "[Subject] is safe with [method] at [limit, with source]." |
| "Contact us for pricing." | Prove | The range, what moves it, then the link |
| "There are pros and cons." | Shape | A table with who each suits |

Five before and after pairs, one of them a section to leave alone, are at the end of `references/section-faults.md`.

**How far to go**

| Edit | Use when | Touches |
|---|---|---|
| Light | One or two tests fail | A heading, a pronoun, a first line |
| Medium | The answer is there, in the wrong place or shape | Order, and the join between paragraphs |
| Heavy | The answer is missing | New text from a fact, or a slot. Show this one to the owner first |

## Step 5. Add the missing angle

- One new section or FAQ answer, for the gap from step 2.
- Backed by something the business knows and others do not. Use `information-gain` when nothing is at hand.
- Placed in the first half when it serves the main question.
- If no gap exists, add nothing. Longer is not better.

## Step 6. Fix the top and the edges

- One sentence answer under the title.
- Three to five standalone facts as a summary, when the page is long enough to need one.
- Visible updated date, equal to the markup, set to the day of this real change.
- Title tag and description that agree with the new opening. Leave a title that earns well.
- Anchors. If a heading's `id` changes, keep the old one too, because other pages may link to it.
- FAQ markup equal to the new text. Pass it to `aeo-schema`.
- Internal links from two related pages, with anchors that say what the page answers.

## Look where a careless pass does not

- Text folded in accordions and tabs, and the separate mobile copy some builders keep.
- The description field, social text and schema description holding the old claim.
- Alt text and captions.
- Tables pasted as images.
- Translated versions of the page.
- Excerpts of this page printed on category pages.
- A review or updated date printed by the template, whatever you typed.

## Score before and after

| Category | Points |
|---|---|
| Sections that answer in the first sentence | 25 |
| Sections that stand alone | 15 |
| Question headings | 10 |
| Specific, sourced claims | 20 |
| Limits stated | 10 |
| New information the cited pages lack | 10 |
| Facts current and consistent | 10 |

Score each category by the share of sections that pass. Pass is 80 as a starting value you can change, and no category may fall below its old score. Show both columns.

## Step 7. Recheck

Before anything is handed over, compare the versions.

```
python "${CLAUDE_SKILL_DIR}/scripts/facts_diff.py" old.html new.html
```

It lists every figure, link, image and heading id that is in only one version. Every missing one needs a reason, and every added figure needs a source. It cannot see a fact without a number, so go through the fact list by hand as well.

The checks for the person who applies the draft (Z1 to Z12), the change log and what to do if results get worse are in `references/publish-and-recover.md`.

- After publishing, open the live page and confirm the raw HTML holds the new text.
- Ask Google and Bing to recrawl.
- Look at live search engines after a couple of weeks, and at Google's AI features later. These are practitioner estimates, not promises.
- Compare position and clicks with the saved numbers. If they fall clearly and stay down, restore the old section, not the whole page.
- Still not cited after a long wait. The competitor has an edge the text cannot fix. Look at independent mentions, or aim at a narrower question.

## Ask only when it changes the work

- "Which figure is right?" when two disagree.
- "Can I remove this section?" with the reason and what would be lost. Recommend folding it into another.
- "Do you have a real number for this?" List all of them in one message.

## Done when

- Every section has a decision, and untouched sections are identical to the saved copy.
- The comparison script was run, and each line it printed has a reason or a source.
- Every fact on the step 1 list is still there, corrected, or removed with a yes.
- Every rewritten section passes all seven tests, or carries a "[fact needed]".
- Both scores are shown, and the change log is ready to paste.

## Write up

**Verdict (two lines).** What stopped the page being quoted, and whether the address stays.

**Section decisions (table)**

| Section | Tests failed | Decision | Effort |
|---|---|---|---|

**Before and after,** one pair per changed section, with the failed tests named under the old text.

**New section,** with the gap it fills.

**Score (table).** Category, before, after.

**Change log (bullets).** What changed, date, what stayed.

**Still open (bullets).** Facts needed, sections waiting for a yes, anything not checked.

## Illustration

*Birch and Beam, an invented furniture shop, with a made up help page to show the moves.*

Before. H2 "Good to know". "We love helping you create a home. As described earlier, it is important to secure furniture. Fixings may vary."

- Fails 1, 2, 3, 4 and 5.

After. H2 "Do I have to fix a tall chest of drawers to the wall?" "Yes. A tall chest of drawers must be fixed to the wall, because it can tip over when drawers are open or a child climbs on it. The fixing kit comes with the furniture. The screws and plugs depend on your wall, so choose them for plasterboard, brick or wood."

- Lift, name, bind and limit were enough. No new figure was needed.
- "The fixing kit comes with the furniture" goes on the check list, to be confirmed against the current product page.

## Hand-offs

- `aeo-schema` for the updated dates and FAQ, `faq-blocks` for the FAQ itself.
- `citation-tracking` with the question ids and the publish date.
- `answer-first-writing` when a split creates a new page.
