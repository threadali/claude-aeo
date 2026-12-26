---
name: faq-blocks
description: Write FAQ blocks that AI engines can quote, each answer in four sentences or fewer with a direct answer, how it works, an optional brand point and a limit, scored before use. Use when asked to write FAQs for AEO, add an FAQ section to a page, write questions and answers for AI Overviews or ChatGPT, improve weak FAQ answers, or decide how many FAQs a page needs and how many should mention the brand.
metadata:
  version: 2.0.0
---

# FAQ blocks

A good FAQ answer is a ready made passage. One question, one complete answer, nothing that depends on the rest of the page. That is why it can be quoted as it stands.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Draft questions and answers from the page, the map, tickets and public questions.
- Split, merge and reorder drafts.

**Ask first**
- Any answer about refunds, guarantees, safety, health, law or contract terms. Quote the owner's policy or leave a slot.
- Removing an existing FAQ that customers or support link to.

**Never**
- Invent a question to fill a quota, or a brand question nobody asked.
- Invent a price, time or figure. Write "[fact needed]".
- Open with "it depends". Say what it depends on and give the common case.
- Paste the same FAQ on many pages.
- Promise a rich result. Google no longer shows FAQ rich results.

## Know the case first

| Page | Usual number | Brand questions | Best sources |
|---|---|---|---|
| Answer article | 3 to 8 | None to two | Fan-out rows marked FAQ, follow ups in engines |
| Service page | 4 to 8 | About half. Process, price, area | Calls, quotes, complaints |
| Product page | 4 to 8 | Most. Fit, compatibility, care, returns | Product questions, returns, reviews |
| Pricing page | 5 to 10 | Most. Billing, limits, cancelling | Sales objections, billing tickets |
| Comparison page | 3 to 6 | Balanced between the options | Reviews, switching questions |
| Central help or FAQ page | As many as needed, in groups | Most | Tickets. Each answer links to its full page |

Fewer than three real questions is not worth a block, so fold them into the body. More than eight on an article usually means the FAQ repeats the body or drifts to another topic.

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| The page text | Yes | What is already answered | Ask for it |
| Real questions | Yes | The block | `question-research`, or ask for the five questions support answers most |
| Policies and price list | For brand questions | Correct answers | "[fact needed]" |
| Map from `fan-out-map` | Helps | Rows marked FAQ | "skipped: no map" |
| Live follow up questions | Helps | Wording | "skipped: no live results" |

A policy page outranks a sales page, and the owner outranks both. If the page and the policy disagree, ask.

## Step 1. Choose the questions

Every question passes all four.

| Test | Pass | Otherwise |
|---|---|---|
| Real | You can name where it was asked | Drop it |
| Not answered | The body does not answer it | Drop it, or cut it from the body |
| Belongs here | Same reader, same stage as the page | Send it to the page that owns it |
| Answerable now | A full answer fits in a few sentences | Make it a section or a page |

Put the question that most often stops a sale first, not the easiest one. `references/question-shapes.md` lists shapes per kind of page to search for, and the questions owners tend to avoid.

**Balance.** Many people reading an answer page do not know the brand yet, so most questions are about the topic. Add a brand question only when buyers really ask it.

## Step 2. Word the question

- One question. Split "how much does it cost and how long does it take" in two.
- The buyer's words, with the thing named. "Is a heat pump noisy at night?" and not "Is it noisy?".
- Carries the constraint when the answer needs it.
- No sales message inside. "Why are we the best choice?" is not a question anyone asks.
- Different from every heading on the page.

## Step 3. Write the answer in up to four sentences

Four jobs, so at most four sentences.

| Sentence | Job | Example shape |
|---|---|---|
| 1 | The direct answer. Yes, no or the fact | "Yes, a [thing] works in [condition]." |
| 2 | How or why | "It does this by [mechanism]." |
| 3 | The brand point, only when relevant | "[Brand] [does specific thing]." |
| 4 | The limit | "It does not suit [case], where [other option] is better." |

- Aim for about 20 seconds read aloud, around 50 words. A much longer answer usually means the question is too broad.
- Name the subject in sentence one.
- Give a range with a unit, a place and a date where the figure can change.
- Say the uncomfortable part. "No, the deposit is not refundable after the parts are ordered."
- A link is allowed after the answer, never in place of it.

**When "it depends" is true**

| It depends on | Write |
|---|---|
| One thing | "[Common case]. If [other condition], [other answer]." |
| Two or three things | The common case, then the one that moves it most |
| Many things | The typical range, then where to get an exact figure |

## Step 4. Check, then score

```
python "${CLAUDE_SKILL_DIR}/scripts/faq_check.py" faq.md
python "${CLAUDE_SKILL_DIR}/scripts/faq_check.py" page.html
```

The script counts words and sentences, points at suspects and compares visible text with the markup. Read each answer yourself with lines Q1 to Q9 and A1 to A13 in `references/faq-checks.md`, then score it.

| Two points each | 2 | 1 | 0 |
|---|---|---|---|
| Stands alone | Clear if read with only its question | One vague word | Needs the page |
| Reusable as written | Could be quoted with no edit | Needs a trim | Needs a rewrite |
| Neutral tone | Facts only | One soft phrase | A pitch |
| Explains why | Mechanism or reason given | Hinted | Missing |
| States the limit | Names a case where it is different | Vague, "some cases" | Missing |

Rewrite anything under 8. Then judge the block, with lines B1 to B7 of the same file for the detail.

| Block check | Good |
|---|---|
| Overlap | No answer repeats the body or another answer |
| Agreement | Figures match the body, the price list and the policy |
| Order | Most asked or most costly doubt first |
| Tone | Reads as if one person wrote it |

## Step 5. Improve an FAQ that exists

| What you find | Do |
|---|---|
| Specific, true, scores 8 or more | Keep it word for word |
| Same answer on many pages with one word changed | Keep one. Write a real difference on the others, or remove them |
| A feature list | Take the one feature that answers the question |
| Two questions in one | Split |
| Answer contradicts the policy | Correct it today. This is the only urgent row |
| Nobody asks it | Propose removal |
| Good answer, wrong page | Move it and leave a link |

## Step 6. Publish it well

- The full answer is in the HTML the server sends. Accordions are fine when the text is in the source. Text loaded on click is not.
- Question as a real heading, answer directly under it.
- One FAQ block per page.
- FAQPage markup only when question and answer match the page word for word. Hand this to `aeo-schema`.
- An anchor per question, so support can link to it.
- Lines P1 to P6 of `references/faq-checks.md` pass on the live page.

## Look where a careless pass does not

- A second FAQ block printed by a theme or app, with older answers.
- Markup left from a previous version of the text.
- Marketplace Q&A and business profile questions, which customers can see and nobody updates.
- Chatbot answers that say something else.
- Answers with a year, a season or a staff name in them.
- Currency and units on pages for other countries.

## Ask only when it changes the work

- "Which questions does your team answer every week?" Recommend asking the person who answers the phone.
- "What is the exact policy on [returns, cancelling, warranty]?" Only for the answers that need it. Assume nothing, and leave a slot.

## Done when

- Every question has a named source and passes the four tests.
- Every answer scores 8 or more, or shows a "[fact needed]".
- The script finds no doubles, no pointers to elsewhere and no mismatch with the markup.
- Brand answers were compared with the policy or price list.
- Every line of `references/faq-checks.md` is marked, and P lines are "not checked" until the page is live.

## Write up

**The FAQ,** exactly as it will appear on the page.

**Scores (table)**

| Question | Source | Alone | Reusable | Neutral | Why | Limit | Total | Reason for lost points |
|---|---|---|---|---|---|---|---|---|

**Left out (bullets).** Each question with the reason and where it went.

**Before and after (pairs).** For a rewritten FAQ only.

**Still open (bullets).** Facts and policy lines needed.

## Illustration

*Pagewell, an invented e-reader.*

Weak. "Can I read in the bath and does it have games?" "It depends! Our amazing device has a glare free screen, weeks of battery, thousands of titles, adjustable light and more. Shop now!"

- Two questions, a dodge, a feature list and a pitch. Score 0 for tone, mechanism and limit.

Better. "Can I use a Pagewell in the bath?" "Yes, if the model is rated waterproof. The rating covers a short drop in fresh water, not regular soaking. Older and cheaper models may have no rating at all, so check the exact model before you risk it."

- 2 alone, 2 reusable, 2 neutral, 1 why, 2 limit. Total 9.
- To check before publishing, the rating of each current model on the maker's page.

## Hand-offs

- `aeo-schema` with the final text.
- Questions that grew too large to `fan-out-map`.
- Missing figures to `information-gain`.
