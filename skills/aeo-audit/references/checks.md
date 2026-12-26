# The checks behind each area

Tick each line. Quote what you find with its address. A line that does not apply is "not applicable", with the reason, and leaves the count.

## 1. Access

Run `ai-crawler-access` and copy its gate table. Two quick looks tell you whether the site has a serious problem before the full run.

| Check | Good | Fault | Fix |
|---|---|---|---|
| Search agents in robots.txt | Allowed on all five pages | OAI-SearchBot, PerplexityBot, Claude-SearchBot, Bingbot or Googlebot blocked, by name or by `*` | Named allow group |
| Raw HTML | The opening answer is in the source the server sends | Empty shell, loader text or "enable JavaScript" | Prerender or server rendering |

## 2. Organic floor

Engines mostly draw on pages that are already indexed and competitive. Google states that a page must be indexed and allowed to show a snippet to appear in its AI features.

| Check | Good | Fault | Fix |
|---|---|---|---|
| Indexed in Google | URL Inspection says it is on Google | Crawled and not indexed | Improve or merge the page. Resubmitting alone rarely helps |
| Indexed in Bing | Present in Bing Webmaster Tools | Never verified, or absent | Verify, submit the sitemap |
| Ranks for its question | Somewhere in the first five pages, ideally the first two | Nowhere | SEO work before AEO work |
| One page per question | A single clear owner | Two or more pages answer it with different facts | Keep the strongest, fold the others in, redirect |
| Internal links | At least two relevant pages link to it in body text | Reachable only from a sitemap | Link from the hub and one related answer |
| Canonical | Points to itself | Points to a page without the answer | Correct it |

## 3. Answer structure

Score each page with the ten point checklist, then look for patterns across pages.

| Pattern | What it tells you |
|---|---|
| Every page opens with a warm up | A house style problem. Fix the writing brief, not only the pages |
| Label headings on one template | The template prints them. One developer fix covers many pages |
| Good answers sitting low on the page | The page was written to keep people scrolling. Move answers up |
| Sections over about 250 words under one heading | Two questions share a heading. Split them |
| Very short sections with no condition or number | Nothing to quote. Add the fact, not more words |

## 4. Evidence

| Check | Points | Good | Fault | Fix |
|---|---|---|---|---|
| Specific claims | 6 | Most sections hold a number, threshold, time frame or named condition | General advice that any site could print | Add the figure the business knows |
| Original information | 6 | At least one fact per page found nowhere else, with sample and period | None on any page | Run `information-gain` |
| Sources | 2 | Outside facts name the source and year in the sentence and link to the original | "Studies show", or a link to another blog quoting it | Find the original, or cut the claim |
| Dates | 2 | A visible updated date that matches the markup and a real change | No date, or a date that changes with no change in the text | Show the real one |
| Named people | 4 | A real author or reviewer with a page that proves the experience | "Admin", "Team", or a person who cannot be found anywhere | Name the real person. Never invent one |

**Claims that need a second look every time**
- Superlatives such as first, best, leading or number one. Each needs proof next to it, or it goes.
- Round numbers with no period, such as "thousands of customers".
- Health, safety, legal and savings claims.
- Comparisons with a named competitor and no source.
- Awards with no year or no awarding body.
- A figure that differs between two pages. List both.

## 5. Entity and reputation

| Check | Points | Good | Fault | Fix |
|---|---|---|---|---|
| Same description | 5 | Home, about, footer, markup and main profiles say the same thing in close wording | Category or audience differs between places | `entity-building` |
| Same details | 2 | Name, address, phone, founding year and founder agree everywhere | Any variant | List all variants, ask which is right |
| Linked profiles | 2 | Organization markup lists official profiles, and each links back | Dead, missing or unofficial profiles | `aeo-schema` |
| Independent mentions | 3 | Named and described on several sites the brand does not control, some within the last year | Only its own pages and paid listings | `brand-mentions` |
| Real reviews | 3 | Recent reviews on a platform that checks them, answered by the business | None, very old, or copied to the site with no source | Ask real customers |

Search for the brand name with its category, with "reviews" and with "alternatives". Read the first page of each. This is close to what an assistant reads when asked the same thing.

## 6. Measurement

| Check | Points | Good | Fault | Fix |
|---|---|---|---|---|
| Baseline | 5 | 20 or more questions, three or more engines, repeated runs, written conditions | One screenshot, or nothing | `ai-visibility-baseline` |
| Referral segment | 3 | AI assistants grouped apart from other referrals | Visits buried in Referral | `citation-tracking` |
| Repeat date | 2 | A date and a named person | Nobody owns it | Set both |

## Quirks worth knowing

- A page can rank first and never be cited, when its answer is spread over six paragraphs. Ranking and quoting are different tests.
- Asking an assistant "why don't you cite us" gives a plausible story, not evidence. Use what it cites, not what it says about itself.
- The same question asked twice can return different sources. Never report a single run as a fact about the engine.
- Site templates often print the author and date in the markup and not on the page. Check both.
- Editing a page builder's visible text may leave the old wording in a mobile only copy of the same block. Search the source for the old phrase after a fix.
