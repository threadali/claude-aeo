---
name: brand-mentions
description: Earn the third party mentions, reviews, press quotes and community answers that AI engines may cite when they recommend brands, with a mention audit against cited competitors, a monthly plan, outreach drafts and honest review requests. Use when asked how to get mentioned by ChatGPT or Perplexity, build AI search authority off site, get more brand mentions, earn press for AI visibility, use Reddit or YouTube for GEO, get reviews that help AI answers, or why competitors are recommended by AI and we are not. Also use when someone plans fake or extra Reddit accounts, seeded reviews or other planted mentions, so they get one warning and a real plan instead.
metadata:
  version: 2.0.0
---

# Brand mentions

Ask an assistant to recommend a brand and open its sources. In our experience many of them are other people's pages, such as press, reviews, threads, videos and lists, and fewer are the brand's own. How engines weigh them is not published, so check it in your category in step 2 before you spend. The aim holds either way. The brand is named, described correctly, and named in many independent places.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Search for mentions, log them and compare with competitors.
- Draft requests, replies, quotes and pitches, marked for approval.

**Ask first**
- Anything sent, posted or paid for. The person sends it.
- Contacting customers. Check they agreed to be contacted.
- Sponsored lists or paid placements. They must be labelled, and the spend is the owner's call.

**Never**
- Post, pitch or review on the person's behalf.
- Write a review for a customer to paste.
- Offer a reward for a review where the platform bans it, as Google does. Never tie a reward to what is said, and never ask only happy customers.
- Invent a statistic, a quote or an expert.

**When someone plans fake accounts or seeded reviews.** Say it once. Fake reviews and sock puppet accounts break platform rules, can get the brand's name banned from a community, and can break the law. In the United States the FTC has a rule on fake reviews, explained in [its questions and answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers). This is not legal advice, so other countries and hard cases go to a lawyer. Moderators look for them. Say the decision is theirs. Then give the real plan below.

## Know the case first

| Case | Best first moves | Weak moves |
|---|---|---|
| Local business | Business profile reviews, local press, trade body, supplier pages | National roundups |
| SaaS | Review sites, integration directories, comparison lists, user communities | General press releases |
| Shop or brand | Independent tests, video reviews, gift guides, retailer reviews | Coupon sites |
| Professional services | Expert quotes, sector publications, podcasts, conference pages | Generic directories |
| New brand | Launch communities, partners, founder's own network, one good data point | Awards |
| Sensitive field (health, money, law) | Professional bodies, registers, qualified author pieces | Community threads |
| Bad reputation today | Fix the cause and answer reviews before asking for more | Any push for volume |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Brand, category, two or three competitors | Yes | The comparison | Ask, or take those an engine names |
| Domains that engines cite | Helps most | Which sites decide the answer | "skipped: no baseline". Use page one of the search results for "best [category] for [use]" |
| Positioning sentence | Yes | Right description | `entity-building`, or a draft marked so |
| One citable fact | Helps | A reason to quote | `information-gain`, or "[fact needed]" |
| Customer list with consent | Helps | Reviews | "skipped: no contactable customers" |
| Owner's relationships | Helps | Quick wins | Ask for partners, suppliers, clients with blogs |

Only log a mention you opened and read. A snippet can be about another firm with the same name. Lines M1 to M9 in `references/source-checks.md` say what counts, and what to do with copies, paid pieces and undated pages.

## Step 1. Audit mentions of the brand

Search for these, and open what you find.
- The name in quotes, without the own site.
- Name with "review", "alternatives", "vs", "scam", "reddit".
- Old names and common misspellings.
- Video titles and descriptions, podcast notes, community threads.
- Founder's name with the category.

Log each in `mentions.csv`.

| Column | Fill in |
|---|---|
| type | press, review, community, list, video, podcast, partner, directory |
| described_as | Exact words |
| sentiment | positive, neutral, negative |
| date | Of the page, not of your search |
| links_to_site | yes or no |
| cited_by_ai | yes when an engine used that page in the baseline |
| entry_effort | easy, medium or hard to get into |

## Step 2. Audit the competitor who gets recommended

Take the pages engines cite. For each competitor named there, log the same rows. Then run this.

```
python "${CLAUDE_SKILL_DIR}/scripts/mention_gap.py" mentions.csv --own "<Brand>"
```

The result is the list of sites that name a competitor and not you, with sites cited by AI first and easy ones before hard ones.

For each of the top ten, read how the page chose who to include. That sentence is the entry condition.

## Step 3. Choose where to spend effort

| Priority | Condition | Typical examples |
|---|---|---|
| 1 | Cited by AI, open to entry, competitor present | Review sites, roundups that accept suggestions, integration directories |
| 2 | Already names us, wrongly or thinly | Correct it. Cheaper than a new one |
| 3 | Natural relation exists | Supplier, partner, client and association pages |
| 4 | Editors or hosts who cover the category | Expert quote, podcast, guest explanation |
| 5 | Our own data can earn it | A small study with outreach |
| 6 | Slow and uncertain | Awards, conferences, books |

Before a place goes on the plan, run its group in `references/source-checks.md`. There are separate lines for review sites, roundups, communities, press, video, and partners.

**Leave out** lists that sell places without a label, link farms, sites with no real readers, and any page you would not show a customer.

## Step 4. Make each mention carry the right words

- Give every partner, host and journalist the same one sentence description.
- Give one fact, with sample and period. "According to [Brand]'s analysis of [sample]" beats "tools like [Brand]".
- Ask for category and audience to be named beside the brand.
- Do not dictate praise. Accuracy is a fair request, adjectives are not.

## Step 5. Reviews

| Point | Do |
|---|---|
| Who | Every recent customer, not only the happy ones |
| When | Once they have the result, often two to three weeks after |
| Where | The platforms your buyers read, checking first which ones engines cite in this category |
| Ask for | An honest review and nothing more. [Google's policy](https://support.google.com/contributionpolicy/answer/7400114) does not allow a request for particular content |
| Platform rules | Read them first. Google allows no reward of any kind and no picking of happy customers. [Yelp](https://www.yelp-support.com/article/Don-t-Ask-for-Reviews?l=en_US) asks firms not to request reviews at all. Both read on 26 December 2026 |
| How often | A steady few each week. Forty in one day looks bought, and may be removed |
| Reply | To all, within a few days. Short, specific, no template |
| Negative ones | Thank, say what happened, say what changed, move details to private |

A specific review describes a use case, which a reader can match to their own question. Star counts cannot do that. Whether engines do the same is a fair guess, not a known fact. The honest way to more specific words is in your own reply, which can name the job that was done.

Google's guide to AI features says that chasing inauthentic mentions is not as helpful as it might seem. That is one more reason to earn them.

## Step 6. Communities

- One named person, real account, with the employer in the profile.
- Read the rules of the group and a month of threads first.
- Answer fully without the brand. Mention it only when it truly answers the question, and disclose the link.
- Correct wrong facts about the brand politely, once, with a source.
- Most answers should not name the brand at all.
- Do not start a thread asking what people think of your own brand while hiding who you are.
- Old threads found among an engine's sources are worth a late, honest answer when the thread is open.

## Step 7. Press, podcasts and video

- Offer an answer to a question the journalist or host is already covering.
- Pitch short enough to read on a phone without scrolling. Why now, the fact, who can speak, one link.
- One person at a time, by name, after reading two of their pieces.
- One follow up after several days, then stop.
- For video reviewers, send the product with no conditions, and accept the verdict.
- Transcripts and show notes should hold the name spelled right, since that is what gets read.

Draft shapes are in `references/monthly-plan.md`.

## Step 8. Keep the rhythm

Aim for steady work, often about one new independent source a month, because a burst followed by silence leaves only old pages to find. A month with no honest opening is fine. The four week plan is in `references/monthly-plan.md`.

## Judge the footprint

Compare with the competitor who is recommended most, and say in words where each stands. The comparison means nothing outside this pair.

| Look at | Behind when | Then |
|---|---|---|
| The sites AI cites | They are on most, you are on few | Priorities 1 to 3 in step 3 |
| Descriptions | Category or audience is wrong anywhere large | Correct those before adding any |
| Reviews | Old, vague or unanswered | Step 5 |
| Independent sources | Mostly your own or paid pages | Press and your own data, priorities 4 and 5 |
| Freshness | Nothing new in months | The monthly rhythm |

Level on all five, keep the rhythm and work on something else.

## Look where a careless pass does not

- Mentions without a link. Link tools miss them.
- Pages that use the old name.
- Lists where the brand appears under "others".
- Podcasts whose transcript misspells the name.
- Supplier and customer sites, the easiest yes there is.
- Threads where someone asked for exactly this, and nobody from the firm answered.
- Third party pages with an old price, which an engine may repeat.
- Mentions in other languages.

## Ask only when it changes the work

- "Who can speak in public for the company?" Recommend the founder or the person doing the work.
- "Which customers may we contact?" Assume none until told.
- "Is there a budget for samples or tools?" Assume none. The plan works without.

## Done when

- Mentions of the brand and at least one recommended competitor are logged from opened pages.
- Every logged mention passed lines M1 to M9, and copies are counted once. Votes and likes were read as attention, not as proof that a post is right.
- The gap list is ordered, and the top ten have an entry condition each.
- Each action has an owner and a date.
- At least one outreach draft and one review request are ready, marked for approval.
- Nothing was sent.

## Write up

Give every part on a first answer, even with no data yet. Use placeholders and say what to fill in.

1. **Why this is worth doing (one line).** When engines recommend brands, much of what they cite seems to be other people's pages, more than the brand's own. Say it is an observation, and give the count from step 2 when there is one.
2. **Mention audit (table)**

   | Brand | Mentions | Sites | Main types | Usually described as |
   |---|---|---|---|---|

3. **Gap list (table)**

   | Site | Cited by AI | Names which competitor | Entry condition | Effort |
   |---|---|---|---|---|

4. **Action plan (table)**

   | No. | Action | Owner | By | Effort | Expected effect |
   |---|---|---|---|---|---|

5. **Monthly rhythm (table).**
6. **Drafts for approval.** One outreach message, one review request.
7. **Still open (bullets).** Not checked, needs a yes, facts missing.

## Illustration

*Millfield Oat, an invented oat drink maker. No search was run.*

- **Case.** Consumer brand in a category that many people first meet in coffee shops.
- **Where the independent voice is.** Baristas. A café menu that names the brand is a mention on somebody else's surface, seen at the moment of choice.
- **Gap list.** It would hold local café menus, barista forums, recipe blogs and "best milk alternative for coffee" lists.
- **First three actions.** Ask ten cafés that already pour it to name it on their online menu. Send samples to two home barista channels, with no conditions. Answer one forum question on why some oat drinks split in coffee, as a named person from the company.
- **Not in the plan.** Twenty accounts asking where to buy it.

## Hand-offs

- `entity-building` for profiles and wrong descriptions on pages you control.
- `information-gain` for the fact that earns the quote.
- `ai-answer-correction` for a third party page with wrong facts.
- `citation-tracking` to see whether new sources show up in answers.
