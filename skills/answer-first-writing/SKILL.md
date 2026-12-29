---
name: answer-first-writing
description: Write an article or page built to be quoted by AI answer engines, with the answer in the first sentence, a short summary, question headings that each stand alone, specific claims with proof, original information, an FAQ block and a natural product mention. Use when asked to write an AEO article, a GEO optimised blog post, content for AI search, content that ChatGPT or Perplexity will cite, an answer page, a page for Google AI Overviews, or to turn a fan-out map into a draft.
metadata:
  version: 2.0.0
---

# Answer first writing

When you open the sources behind an AI answer, you mostly find one passage used and not the whole page. So our working rule, which `citation-tracking` can test, is that every section has to answer its own question in its first lines and make sense when read alone. Then it needs something worth citing, a fact the engine does not already have.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Draft the whole page, the FAQ, the image briefs and the title options.
- Use facts from the owner's documents, the site and named public sources.

**Ask first**
- Using a customer's name, words or result.
- Any promise, guarantee, price or legal, health or safety statement not already public on the site.
- Naming a competitor.

**Never**
- Make up a number, quote, study, review, credential or author.
- Drop a limit or a warning to sound more confident.
- Publish for the person.
- Copy sentences from the pages you read. Take facts, name the source, write your own words.

## Know the case first

| Case | What changes |
|---|---|
| Decision page ("best for", price, "is it right for me") | Verdict in line one, then who it does not suit. Prices with a date |
| How to page | Numbered steps come right after the opening answer. Tools, time and failure signs included |
| Problem page | Most likely cause first, how to tell causes apart, what is urgent |
| Explainer | Plain definition, one everyday example, then what it changes for the reader |
| Local page | What is different here, with local figures. A place name swapped into generic text is not a local page |
| Health, money, law or safety | Qualified reviewer named, primary sources, when to get help in person near the top |
| Page exists already | Stop. Use `answer-block-rewrite` and keep the address |

The order of the page for each type, what its first sentence must hold and the mistakes that belong to it are in `references/page-types.md`. When a page is two types at once, plan it by the question in the title and borrow single sections from the other.

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Core question, persona, stage | Yes | Direction | Take from `fan-out-map`, or draft and mark it |
| Heading list with one line answers | Yes | Structure | Run `fan-out-map` first |
| One piece of original information | Yes | What readers get here and nowhere else | Ask once. If there is none, say so in the write up |
| Language bank | Helps | Buyer wording | Use the words in reviews and tickets |
| Positioning sentence | Helps | The brand described the same way | Use the home page wording, marked "to confirm" |
| Author with real experience | Helps | Trust | Leave "[author needed]". Never invent one |

**Order of trust for facts.** Official bodies, registers and standards for anything they cover, even when the owner says otherwise. Then the owner's records and documents for their own business, the maker's own page, original research, respected press. An owner's remark can prove what the product does. It cannot prove results, health, safety, legal or rival claims. Blogs that repeat a figure are not a source. Follow the link to where it was first published.

**When sources disagree.** Do not average and do not pick the nicer number. Say what each measured, or ask the owner when it is their own fact.

## Step 1. Plan before writing

Read the pages that rank or get cited for the question, and write one line on what this page will give that they do not. That can be a fact, a case they skip, a clearer choice or a correction. The same points in new words do not count. If you find nothing, tell the person before drafting and suggest what would change that.

1. Write the one sentence answer. If it needs "and also", you have two pages.
2. Write one line under each heading saying what the reader will know after it.
3. Put a fact next to each heading, with its source. Headings with no fact get "[fact needed]" now, not after drafting.
4. Fill the fact table before the text. One row per claim with source, date read, exact figure and what it measured. Writing from the table is quicker than hunting for sources afterwards, and it stops a remembered number from slipping in.
5. Decide where the original information goes. It belongs in the section that asks its question, in the first half of the page.
6. Choose the shape of each section.

| The heading asks | Shape |
|---|---|
| What, why, whether | Paragraph |
| How to, in what order | Numbered steps, each starting with a verb |
| Which kinds, what to bring | Bulleted list |
| This or that, sizes, prices | Table with units in the header |
| How much | The range first, then what moves it, then a table if there are cases |

**When a fact is missing**

| Situation | Do |
|---|---|
| The owner would know | "[fact needed, from whom]" in the draft and in the list at the end |
| A public body would know and you can look | Look, then cite the original |
| Sources give different figures | Say both and what each measured, or leave the figure out |
| Nobody can know | Say it is not known, and give what is known instead |
| The section has no point without it | Hold the section back. Do not fill it with general advice |

## Step 2. Write in page order

1. **Title.** The question, or a direct answer to it, in the buyer's words and without a colon.
2. **Summary.** A few bullets near the top when the page is long enough to need them. Each is a complete fact that works alone. "Prices vary by size" is a teaser. The price range is a fact.
3. **Opening answer.** One sentence that fully answers the core question and says who it applies to. Ideally 20 to 40 words, short enough to say in one breath. If it will not fit, the question is really two.
4. **Proof.** Two or three short paragraphs that back the answer with a mechanism, a number or an example. No new topics.
5. **Cover sections.** One H2 per kept sub question, built with the section template.
6. **FAQ.** Real questions the body does not answer, as many as there are, written with `faq-blocks`. None is fine.
7. **Next steps.** Links to the related answer pages a reader would want next, and one factual product mention.
8. **Author, date, sources.** Name, one line of relevant experience, updated date, and the list of sources with dates.

## Step 3. Build each section

The template and a filled example are in `references/section-template.md`. Each section has four parts.

| Part | Job | Test |
|---|---|---|
| Direct answer | Two or three sentences, ideally 30 to 70 words. The answer, then the condition or number that makes it true | Still right when quoted with nothing around it |
| How it works | The reason or mechanism | A reader could explain it to somebody else |
| Proof | Number with source and date, a real result, or a worked example | A competitor could not print the same line |
| Limit | When it does not apply, and what to do then | Names a real person or case |

Skip a part only when it would be filler. Never skip the direct answer.

## Step 4. Write sentences that survive being lifted

- Start the answer with the subject's name. "A heat pump works at..." and not "It works at...".
- Put the condition in the same sentence as the claim. A quote may stop before the next one.
- Give units, currency, place and year with every figure.
- Prefer "between 8 and 12 weeks in most cases" to "usually quick".
- Name the source inside the sentence. "The UK's HSE says…" travels with the quote. A footnote does not.
- A figure you know from general knowledge still needs its source. If you cannot name one, write "[source needed]" where it stands.
- Keep most sentences and paragraphs short, and vary them so it reads like a person.
- Say each thing once.
- Write the substance first. Then check the buyer's phrases sit where they fit. Never add a sentence only to hold a phrase.
- Remove "in today's world", "it is important to note", "whether you are X or Y" and any opening that could start any article.
- No "as mentioned above", and no "this" or "it" that points to another section.

## Step 5. Mention the product as a fact

| Place it | Skip it |
|---|---|
| The point just made is a problem the product solves | The section is about safety, law or a choice where you are not neutral |
| You can name the feature and the mechanism | You would need an adjective to make it sound good |
| The reader would otherwise ask how to do it | It was already mentioned in the section before |

About every second section is plenty, and none is fine. The pattern is "[Brand]'s [feature] does [mechanism]". Never "check out" or "best in class". Say once on the page that the brand is yours when you compare or recommend.

## Step 6. Add what text cannot do

- An original visual where it explains something faster than words, such as a chart, a labelled photo or an annotated screenshot.
- Every fact in an image is also in the text, because you cannot count on every reader or fetcher to read an image.
- Alt text says what the image shows, with its key figure.
- Tables are real HTML tables with a header row, not pictures.

## Step 7. Measure, then read

```
python "${CLAUDE_SKILL_DIR}/../aeo-audit/scripts/page_facts.py" draft.md
```

Read every flag and fix the ones that are real. Then go through lines W1 to W57 in `references/edit-checks.md`, truth first, words later. A page can lose a paragraph in the truth checks, and it is wasted effort to polish that paragraph before.

After that, do the five reading passes.

1. **Alone.** Cover everything above a section and read it. If it needs the hidden part, rewrite it.
2. **Sceptic.** Ask "says who" at each claim. Add the source, soften to what you know, or cut.
3. **Stranger.** Would the persona use these words? Replace the trade's words with theirs, and explain the ones that must stay.
4. **Honest seller.** Would you show this to a customer who should buy something else? If not, the limits are missing.
5. **New.** Find the line from step 1 in the finished text. If a reader of the other pages would learn nothing here, go back to step 1 or tell the person so.

## Look where a careless pass does not

- The meta description and title tag. Write them with the same answer, or they contradict the page.
- The summary bullets and the opening answer giving two different numbers.
- Alt text and captions with an older figure.
- Dates in the text ("this year") that go wrong in January.
- A unit switch between sections.
- The FAQ quietly contradicting the body.
- Headings generated as a template label by the site. Check on the staging page.

## Ask only when it changes the work

- "What have you measured or seen yourselves about this?" Always worth asking. Recommend job records or tickets. Without an answer, carry on and mark the draft.
- "Who signs this page?" Recommend the person who does the work.
- "Short, medium or long?" Recommend the length the kept questions need.

## Done when

- The first sentence after the title and summary answers the core question.
- Every kept row of the map is a section or an FAQ, or its absence is explained.
- What this page gives that the others do not is on the page, or the write up says plainly that there is nothing new.
- No unsourced figure is left without a "[source needed]" or "[fact needed]" mark.
- W1 to W10 have no open fault. A page with an unproven figure is not finished, however well it reads.
- All five reading passes were done on the final text.

## Write up

1. **The page,** ready to paste, in page order.
2. **Title and description options.** Two of each.
3. **What is new here, and what is still weak (two or three lines).**
4. **Facts and sources (table)**

   | Claim | Source | Date |
   |---|---|---|

5. **For the owner, only when needed.** Missing facts, and sentences only they can confirm. For each give the sentence, why it needs them, what we found, and room for the answer.
6. **Visual briefs (bullets).** What to show, the data behind it, the alt text.

## Illustration

*Staylark, an invented home rental platform. Figures are left as slots.*

Heading. "Who pays for damage in a Staylark home?"

Weak. "At the end of the day, peace of mind matters. As we saw above, it offers protection that varies. Hosts should always check the details."

- Opens with a phrase that fits any article, points to another section, and answers nothing.

Better. "The guest who caused the damage is expected to pay, and Staylark asks them first. If the guest does not pay, the host can claim under Staylark's damage cover, up to [limit, from the current terms, with date]. Ordinary wear is not covered."

- Names the subject, gives the order of events, carries the limit, and leaves the figure as a slot with its source and not a guess.
- Before it goes live, each statement is checked against the current terms, because platform rules change.

## Hand-offs

- FAQ to `faq-blocks`, markup to `aeo-schema`, versus tables to `comparison-answers`.
- Missing facts to `information-gain`.
- After publishing, the question ids go to `citation-tracking`, and the main question to `featured-snippets` when the page reaches the first page of Google.
