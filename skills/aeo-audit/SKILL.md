---
name: aeo-audit
description: Audit a whole site for answer engine optimization and AI search readiness, judging access, answer structure, evidence, entity clarity, off site reputation and measurement, then rank every fix by impact and effort. Use when asked for an AEO audit, GEO audit, AI SEO audit, LLM SEO audit, AI search audit or AI visibility audit, why a brand is not cited by ChatGPT, Perplexity, Claude, Gemini or Google AI Overviews, how ready a site is for AI answers, or where to start with answer engine optimization.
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
- Read "not checked" as good or bad. An area nobody could check has no verdict.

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
| An answer log from `ai-visibility-baseline` | Helps | What engines say today | "skipped: no baseline", and measurement is a finding |

For what a register or regulator records, such as the legal name, registration date or a licence, the official source beats the owner's word. For prices, products and places served, take the owner's documents, then the owner, then the site, then third party pages. When two still disagree, list both with their addresses and ask. Never pick one.

## Step 1. Set the scope

1. List the target questions and tag each as problem, options, comparison or decision.
2. Match each question to the one page that should answer it. "No page" is a finding, not a blank.
3. Pick about five pages to read in full. Take the pages behind the most valuable questions, and never five from one template.
4. Read the header, footer, about page, contact page and one author page as well. They carry the entity facts.
5. Save raw HTML for each page, and the HTML after scripts for at least one page per template.
6. Copy the five main facts into a small sheet before you read. What the business is, who it serves, price or price range, places served, founding year. Add a row each time a page, profile or markup block says something different.

**How to choose the five**

| Situation | Choose |
|---|---|
| Up to about ten pages | Read all of them. Report on those nearest to a sale |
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

## Step 3. Judge the six areas

No engine publishes a scale, so give no total out of 100. Each area gets a verdict in words and the evidence that decided it. If the person asks for a number, give a count, such as "4 of 5 pages open with the answer", and say it is a count.

The line by line checks for each area, with the fault and the fix, are in `references/checks.md`. The page checks are in `references/checklist.md`. Then run the block for the kind of business in `references/site-types.md`.

**The order to work in.** Access lines first, on every sampled page. If a page fails A1 or A2, note it and still read the page, because the owner will want the whole list in one go. Then read each page once from top to bottom before you judge its structure. Judging while reading for the first time makes you miss how the page contradicts itself.

| Area | What decides it | Bears on |
|---|---|---|
| 1. Access | The five gates of `ai-crawler-access` | Both |
| 2. Organic floor | Target pages indexed, ranking anywhere for their question, no two pages fighting for one question | Being the answer |
| 3. Answer structure | The page checklist across the sampled pages | Being the answer |
| 4. Evidence | Specific claims, original information, sources and dates, named people | Both |
| 5. Entity and reputation | One description everywhere, details and profiles linked, independent mentions and real reviews | Being recommended |
| 6. Measurement | A baseline across engines, an AI referral segment, a date for the next run | Both |

| Verdict | Use it when |
|---|---|
| Sound | What matters passes, with evidence. Small faults are listed |
| Weak in places | It works on some pages or profiles. Name the ones where it does not |
| Holding you back | It fails where the valuable questions are, or fails nearly everywhere |
| Not checked | Say what would settle it |

**Two conclusions, kept apart.** Being the page that answers and being the brand that gets recommended are different jobs. The first is worked on your own pages. The second rests more on what others say about you, and a perfect page may not change it. Give each its own finding and its own first action.

**What comes first, whatever else you find**

| Condition | Why it goes first |
|---|---|
| A search agent is blocked on key pages, or key answers need JavaScript | Better text helps nobody who cannot read it |
| Most target pages are not indexed | Google's AI features need the index, so new copy waits |
| An invented review, author, credential or statistic is live on the site | It is a legal and trust risk. Take it down first |
| AI answers describe the brand wrongly and the site itself is the source | New text built on it would spread the wrong fact |

With none of these, start with the weakest area on the page nearest to a sale.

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

Impact is high when the fix removes something from the "comes first" table, touches a question close to a sale, or repairs a fact that is wrong in AI answers. It is low when nobody asks the question or the page already passes.

The method for each common fix, with how to prove it worked, is in `references/fixes.md`.

**When two fixes compete**

| Choose between | Take first | Because |
|---|---|---|
| A wrong fact and a badly placed one | The wrong fact | Moving it up would spread it |
| A template fault and a page fault | The template | One change, many pages |
| An old page that ranks and a new page | The old page | It has already passed the organic floor |
| More mentions and a clear description | The description | New mentions would repeat the confusion |
| Two pages of equal value | The one nearer to a sale | Its reader is closer to buying |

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

- All six areas have a verdict with its reason, or a "not checked".
- The sampled pages were read in full, with failing lines quoted.
- Every line in `references/checks.md` and in the block for this kind of business was looked at. Only faults and unchecked lines go in the report.
- Every finding carries an exact quote and an address, and appears once.
- The fact sheet from step 1 lists every version of every main fact, and none was chosen without asking.
- Every fix names an owner type (developer, writer, marketer or owner), an effort and a skill.
- The three highest impact findings were opened again and still hold.
- After fixes go live, steps 2 and 3 are run again on the same pages, and what failed before is shown beside what it does now.

## Write up

**1. Verdict (one paragraph, then two lines).** The weakest area, what it stops, and the first fix. Then one line on being the page that answers and one on being the brand that is recommended.

**2. Areas (table)**

| Area | Verdict | What decided it |
|---|---|---|

**3. Pages (table)**

| Page | Question it should answer | Failing checks | First fix |
|---|---|---|---|

**4. Findings (short bullets, grouped by area, worst first).** Exact quote, address, why it matters, fix. No table, no repeats. Refer back instead of restating.

**5. Fix list (table)**

| No. | Fix | Helps (answer, recommended or both) | Impact | Effort | Owner | Skill | Expected effect |
|---|---|---|---|---|---|---|---|

Write the expected effect as what becomes possible, such as "PerplexityBot can read the pricing page", never as a promised citation.

**6. Still open (bullets).** What was not checked, why, and what the person needs to do.

**Short version for a client.** Five bullets. Where you stand, the one thing holding you back, what we fix first, what we need from you, when we look again.

## Illustration

*Hallam Vacuums, an invented brand. The findings are made up to show the format.*

- **Case.** Shop and brand. **Question.** "Is a cordless vacuum strong enough for a house with two dogs".
- **Finding, answer structure.** "Engineered to go further" sits under the H2 "Performance" on the product page. The heading is a label and the sentence answers nothing. Fix. Heading "Can a cordless vacuum pick up dog hair from carpet?", then a two sentence answer naming the head to use and the run time on that setting. Skill `answer-block-rewrite`.
- **Finding, evidence.** The run time appears with no test conditions. Fix. State the mode, the head and the floor type beside the number.
- **Area row.** Answer structure, holding you back. Four of the five pages use label headings and open with a slogan.
- **Fix list row.** Rewrite three opening answers, high impact, hours, writer, `answer-block-rewrite`. Expected effect, each section can be quoted alone.

## Hand-offs

| Finding | Next skill | Give it |
|---|---|---|
| Any access gate fails | `ai-crawler-access` | Domain and key pages |
| No question list, or a drafted one | `question-research` | The draft list |
| Questions exist, no order | `answer-gap-grading` | The list and the answer log |
| Some sections of a page fail | `answer-block-rewrite` | The page and its failing checks |
| Most of a page fails, or no page exists | `fan-out-map`, then `answer-first-writing` | The question, persona and stage |
| No original information | `information-gain` | The list of records the business keeps |
| Brand described differently in places | `entity-building` | Every variant with its address |
| Absent from cited third party pages | `brand-mentions` | The cited domains |
| AI says something false | `ai-answer-correction` | The exact claim, engine and date |
| No baseline | `ai-visibility-baseline` | The question list |
