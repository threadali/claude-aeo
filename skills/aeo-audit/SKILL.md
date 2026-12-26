---
name: aeo-audit
description: Audit a whole site for answer engine optimization and AI search readiness, scoring access, answer structure, evidence, entity clarity, off site reputation and measurement, then rank every fix by impact and effort. Use when asked for an AEO audit, GEO audit, AI SEO audit, LLM SEO audit, AI search audit or AI visibility audit, why a brand is not cited by ChatGPT, Perplexity, Claude, Gemini or Google AI Overviews, how ready a site is for AI answers, or where to start with answer engine optimization.
metadata:
  version: 2.0.0
---

# AEO audit

Answers in AI engines usually quote or restate a passage, not a whole page. Our working model is that an engine has to reach the page, find a clean answer, trust the source and recognise the brand. No engine publishes its full method, so treat this as an order of checks and not as a law. The order matters because a later fix is wasted while an earlier one fails.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Read every public page, header, robots.txt, sitemap and profile of the brand.
- Search the brand and the questions on the open web.
- Draft rewrites, markup and requests as part of the fix list.

**Ask first**
- Changing anything on the site, a profile or a listing.
- Contacting a customer, a publisher or a directory.
- Deleting or merging pages. Prefer an update or a redirect, and name what would be lost.

**Never**
- Promise citations or a share of answers. Engines change their answers run to run.
- Invent an AI answer, a review, a statistic, an award or a year in business.
- Report from a word count or a heading alone. Read the passage, then quote it with its address.
- Blend "not checked" into a score. An area nobody could check has no score.

Risky tactics such as fake reviews or planted forum posts get one plain warning. The client decides.

## Know the case first

Write one line on what the business is before checking anything. It decides which pages, proof and profiles count.

| Case | Pages to sample | Proof that counts | Profiles that count |
|---|---|---|---|
| Local or service area business | Main service, prices, area page, one problem page, about | Jobs done, local prices, response times, licences the public can look up | Google Business Profile, Bing Places, Apple Maps, trade registers |
| SaaS or software | Pricing, main use case, one comparison, one integration, one help page | Product limits, benchmarks with a method, changelog dates | Review sites, app marketplaces, documentation, LinkedIn |
| Shop or brand | Top category, two products, one buying guide, returns policy | Measured specs, test results, return reasons | Marketplaces, review sites, retailer pages |
| Publisher | Two evergreen guides, one news page, one author page, about | Named authors, methods, original reporting | Author profiles, press databases |
| Regulated advice (health, money, law) | Two advice pages, one author page, about, complaints or licence page | Qualified reviewer, primary sources, review dates | Regulator registers |
| Marketplace or multi brand group | One page per brand plus the group page | Who owns what, stated plainly | Each brand's own set, never mixed |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Domain and the business in one line | Yes | Scope | Draft the line from the home page and mark it a draft |
| Five to twenty buyer questions | Yes | What the audit is measured against | Draft from the menu, prices and FAQ, and say it is a draft |
| Page source of the sampled pages | Yes | Measured facts | Ask for saved pages. Without them write "skipped: no page source" |
| Search Console | Helps | Real queries, positions, indexing | "skipped: no Search Console" and use live searches |
| Bing Webmaster Tools | Helps | The index Copilot searches, and citation counts in its AI performance report | "skipped: no Bing access" |
| Analytics | Helps | AI referral visits and what they do | "skipped: no analytics" |
| An answer log from `ai-visibility-baseline` | Helps | What engines say today | "skipped: no baseline", and area six cannot pass |

Facts about the business come from the owner first, then the owner's documents, then the site, then official registers, then third party pages. When two disagree, for example two founding years, list both with their addresses and ask. Never pick one.

## Step 1. Set the scope

1. List the target questions and tag each as problem, options, comparison or decision.
2. Match each question to the one page that should answer it. "No page" is a finding, not a blank.
3. Pick five pages to score in full. Take the pages behind the most valuable questions, and never five from one template.
4. Read the header, footer, about page, contact page and one author page as well. They carry the entity facts.
5. Save raw HTML for each page, and the HTML after scripts for at least one page per template.
6. Copy the five main facts into a small sheet before you read. What the business is, who it serves, price or price range, places served, founding year. Add a row each time a page, profile or markup block says something different.

**How to choose the five**

| Situation | Choose |
|---|---|
| Up to about ten pages | Read all of them. Score the five nearest to a sale |
| One strong template and many thin ones | One strong page, two from the thin template, the price page, the about page |
| No price page | The page a buyer would open to find the price. The absence is a finding |
| Help centre carries the answers | At least one help page |
| Several languages | Four pages in the main language and the price page in the second |

## Step 2. Measure

```
python "${CLAUDE_SKILL_DIR}/scripts/page_facts.py" page.html
python "${CLAUDE_SKILL_DIR}/scripts/page_facts.py" raw.html rendered.html --against
```

Run the first line on every sampled page and keep the output with the audit. Run the second on one page per template.

| Output | What it points at | What you still have to read |
|---|---|---|
| First sentence list | Sections that may not open with the answer | Whether the sentence answers the heading above it |
| "label heading" | Headings that are not questions | Whether a buyer would still say it that way. "Prices" on a price page is fine |
| "no number" | Sections with nothing specific | Whether a condition or a named rule does the same job |
| Dates and authors in the markup | Facts the visitor may not see | Whether the page shows the same ones |
| Images without alt text | Facts locked in pictures | The pictures themselves |
| Collapsed or hidden elements | Folded answers | Every one, opened |

The script gives titles, headings, first sentences, section lengths, dates, authors, markup types and suspect phrases. It cannot tell whether an answer is right, clear or useful. Read every first sentence against its heading yourself, then every section it flags, then at least one section it did not flag.

## Step 3. Score the six areas

The 100 points, their split, the caps and the pass at 70 are our starting values. No engine publishes such a scale. Change them when a client's case calls for it, write the change down, and keep it the same for the next audit so that the two can be compared.

Work in this order. The line by line checks for each area, with the fault and the fix, are in `references/checks.md`. Run every line there and mark it pass, fault, not applicable or not checked. The page score is in `references/checklist.md`. Then run the block for the kind of business in `references/site-types.md`.

**The order to work in.** Access lines first, on all five pages. If a page fails A1 or A2, note it and still read the page, because the owner will want the whole list in one go. Then read each page once from top to bottom before you mark any structure line. Marking while reading for the first time makes you miss how the page contradicts itself.

| Area | Points | Where the points come from |
|---|---|---|
| 1. Access | 20 | The five gates of `ai-crawler-access` |
| 2. Organic floor | 10 | Target pages indexed 4, ranking anywhere for their question 4, no two pages fighting for one question 2 |
| 3. Answer structure | 25 | Average page checklist score out of 10, times 2.5 |
| 4. Evidence | 20 | Specific claims 6, original information 6, sources and dates 4, named people 4 |
| 5. Entity and reputation | 15 | One description everywhere 5, details and profiles linked 4, independent mentions and real reviews 6 |
| 6. Measurement | 10 | Baseline across engines 5, AI referral segment 3, a repeat date in the diary 2 |

**What each share of an area's points means**

| Share | Means |
|---|---|
| 90 to 100 percent | Every check passes, with evidence |
| 70 to 89 percent | Small faults that do not stop a citation |
| 40 to 69 percent | Works on some pages or some profiles only |
| 1 to 39 percent | Mostly failing |
| 0 | Failing everywhere, or a critical fault |

**Gates that cap the total**

| Condition | The total cannot pass |
|---|---|
| A search agent is blocked on key pages, or key answers need JavaScript | 40 |
| Most target pages are not indexed | 50 |
| Any invented review, author, credential or statistic is live on the site | 50 |
| AI answers describe the brand wrongly and the site itself is the source | 65 |

**Reading the total**

| Total | Verdict | What to do next |
|---|---|---|
| 85 to 100 | Ready | Spend on mentions, original data and tracking |
| 70 to 84 | Pass, with gaps | Fix the listed sections, then track |
| 50 to 69 | Not ready | Fix the weakest area before writing anything new |
| Under 50 | Blocked | Access, indexing or honesty first. Pause content |

The pass line starts at 70 with no cap in force. The weakest area is reported first, because it holds the rest back. When an area was not checked, score out of the points that were, and print both numbers, such as "52 of 90, measurement not checked".

## Step 4. Look where a careless pass does not

- Accordions, tabs and "read more" blocks. The best answer on the page is often folded away.
- Meta descriptions, schema descriptions and image alt text, which keep old facts long after the page is fixed.
- Old press releases, PDF brochures and `/old` or dated pages that still load.
- Help centre, status page and community on another subdomain. They are as open to a crawler as the main site, and marketing rarely reads them.
- App store and marketplace descriptions written at launch and never touched.
- Author pages that lead to a 404 or to "admin".
- Text inside images, such as price lists and comparison charts.
- Translated pages that carry last year's price.
- The footer. It repeats on every page, so one wrong line there is the most repeated claim on the site.
- The 404 page and thank you pages, when they are indexed.

Lines H1 to H14 in `references/checks.md` turn this into a list to tick. When a place does not exist on this site, write "none" and not a blank.

## Step 5. Turn findings into fixes

Every finding needs five things. The exact text or header, its address, why an engine would stumble on it, the fix, and the skill that does it.

**Write a finding like this**

> **S9, answer structure.** "Plans start from just 49" on `/pricing/`, first line. No currency and no period, so a quote of this line is wrong or useless. Fix. "Plans start at [price and currency] a month, billed yearly, as of [month year]." Minutes, writer, `answer-block-rewrite`.

- One fault, one finding. Ten pages with the same fault are one finding with ten addresses.
- If the cause is a template, say so, and count the pages it covers.
- If you are not sure that it is a fault, put it under "Still open" with the question that would settle it.

**Rank by impact over effort**

| | Hours | Days | Weeks |
|---|---|---|---|
| **High impact.** Opens a gate, or fixes a decision stage page | Do now | Do now | Plan and start |
| **Medium impact.** Improves pages that already rank | Do now | Next | Later |
| **Low impact.** Tidies, no page depends on it | Batch | Later | Drop, and say so |

Impact is high when the fix lifts a cap, touches a question close to a sale, or repairs a fact that is wrong in AI answers. It is low when nobody asks the question or the page already passes.

The method for each common fix, with how to prove it worked, is in `references/fixes.md`.

**When two fixes compete**

| Choose between | Take first | Because |
|---|---|---|
| A wrong fact and a badly placed one | The wrong fact | Moving it up would spread it |
| A template fault and a page fault | The template | One change, many pages |
| An old page that ranks and a new page | The old page | It has already passed the organic floor |
| More mentions and a clear description | The description | New mentions would repeat the confusion |
| Two pages of equal value | The one nearer to a sale | Its citation is worth more |

**Usual order, quickest first**
1. Minutes. robots.txt line, stray `nosnippet`, wrong fact in the footer, missing author name, updated date shown.
2. Hours. Opening answers on the five pages, label headings turned into questions, profile descriptions aligned, AI referral segment.
3. Days. Section rewrites, comparison page, FAQ blocks, linked markup, correction requests.
4. Weeks. Server rendering, a data study, reviews and mentions.
5. Needs approval. Deleting or merging pages, naming customers, changing the brand description, contact with third parties.

## Ask only when it changes the work

Ask once, together, with a recommended answer first.

- "Which description of the company is right?" Only when pages disagree. Recommend the newest one the owner wrote.
- "Which questions bring in the best customers?" Recommend the decision stage ones. Assume that if there is no reply.
- "Can we publish numbers from your own records?" Recommend yes, with names removed.
- "Is AI training on your content acceptable?" Recommend leaving today's setting.

## Done when

- All six areas have a score or a "not checked" with a reason.
- Five pages were read in full, and each has a checklist score with failing lines quoted.
- Every line in `references/checks.md` and in the block for this kind of business has a mark.
- Every finding carries an exact quote and an address, and appears once.
- The fact sheet from step 1 lists every version of every main fact, and none was chosen without asking.
- Every fix names an owner type (developer, writer, marketer or owner), an effort and a skill.
- The three highest impact findings were opened again and still hold.
- After fixes go live, steps 2 and 3 are run again on the same five pages, and both scores are shown side by side.

## Write up

**1. Verdict (one paragraph).** The weakest area, what it stops, and the first fix.

**2. Score sheet (table)**

| Area | Score | Out of | Main reason | Cap |
|---|---|---|---|---|

**3. Page scores (table)**

| Page | Question it should answer | Score out of 10 | Failing checks | First fix |
|---|---|---|---|---|

Under the score sheet, one line of counts. "Lines 98, passed 58, faults 26, not applicable 6, not checked 8" (illustrative).

**4. Findings (short bullets, grouped by area, worst first).** Exact quote, address, why it matters, fix. No table, no repeats. Refer back instead of restating.

**5. Fix list (table)**

| No. | Fix | Area | Impact | Effort | Owner | Skill | Expected effect |
|---|---|---|---|---|---|---|---|

Write the expected effect as what becomes possible, such as "PerplexityBot can read the pricing page", never as a promised citation.

**6. Still open (bullets).** What was not checked, why, and what the person needs to do.

**Short version for a client.** Five bullets. Where you stand, the one thing holding you back, what we fix first, what we need from you, when we look again.

## Illustration

*Hallam Vacuums, an invented brand. The findings are made up to show the format.*

- **Case.** Shop and brand. **Question.** "Is a cordless vacuum strong enough for a house with two dogs".
- **Finding, answer structure.** "Engineered to go further" sits under the H2 "Performance" on the product page. The heading is a label and the sentence answers nothing. Fix. Heading "Can a cordless vacuum pick up dog hair from carpet?", then a two sentence answer naming the head to use and the run time on that setting. Skill `answer-block-rewrite`.
- **Finding, evidence.** The run time appears with no test conditions. Fix. State the mode, the head and the floor type beside the number.
- **Score sheet row.** Answer structure, 12 of 25 (illustrative), label headings on four of five pages, no cap.
- **Fix list row.** Rewrite three opening answers, high impact, hours, writer, `answer-block-rewrite`. Expected effect, each section can be quoted alone.

## Hand-offs

| Finding | Next skill | Give it |
|---|---|---|
| Any access gate fails | `ai-crawler-access` | Domain and key pages |
| No question list, or a drafted one | `question-research` | The draft list |
| Questions exist, no order | `answer-gap-grading` | The list and the answer log |
| Page scores 6 to 8 | `answer-block-rewrite` | The page and its failing checks |
| Page scores 0 to 5, or no page exists | `fan-out-map`, then `answer-first-writing` | The question, persona and stage |
| No original information | `information-gain` | The list of records the business keeps |
| Brand described differently in places | `entity-building` | Every variant with its address |
| Absent from cited third party pages | `brand-mentions` | The cited domains |
| AI says something false | `ai-answer-correction` | The exact claim, engine and date |
| No baseline | `ai-visibility-baseline` | The question list |
