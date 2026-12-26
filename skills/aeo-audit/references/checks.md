# The checks behind each area

Mark every line pass, fault, not applicable or not checked. A fault needs the exact text or header and its address. "Not applicable" and "not checked" both need a reason, and neither counts as a pass. Quote the line number, such as S7, in the findings so the reader can come back to the rule.

A line with a page scope is run on each of the five sampled pages. A line with a site scope is run once.

## 1. Access

Run `ai-crawler-access` and copy its gate table, which gives the 20 points. The lines below tell you before the full run whether the site has a serious problem.

| No. | Check | Scope | Fault | Fix |
|---|---|---|---|---|
| A1 | Search agents allowed in robots.txt | Site | OAI-SearchBot, PerplexityBot, Claude-SearchBot, Bingbot or Googlebot blocked, by name or by `*` | Named allow group |
| A2 | The opening answer is in the raw HTML | Page | Empty shell, loader text or "enable JavaScript" | Prerender or server rendering |
| A3 | Page returns 200 at the address in the menu | Page | A redirect, a soft 404 that says "not found" with status 200, or a server error | Link the final address, return a real 404 for missing pages |
| A4 | No `noindex` or `nosnippet` in the head or the headers | Page | Either one, often left from launch | Remove it, then check the header as well as the tag |
| A5 | Nothing covers or replaces the content on first load | Page | Consent wall, age gate, region picker or sign up wall instead of the text | Overlay the page and leave the text in the HTML |
| A6 | One version of the address answers | Site | `http`, `www` and bare domain each return 200 | One permanent redirect to the chosen version |
| A7 | The help centre and docs hosts were tested too | Site | Different robots.txt, login wall or script only app on the subdomain that holds the best answers | Test each host as its own site |
| A8 | PDF answers have an HTML twin | Site | Price list, spec sheet or policy exists only as a PDF | Publish the same facts as a page and link the PDF from it |

## 2. Organic floor

[Google states](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) that a page must be indexed and allowed to show a snippet to appear in its AI features, and that ordinary search work is what counts there. Since August 2026 the site must also be included under Settings, Search generative AI in Search Console, which is the default. For other engines the link between ranking and citation is something to test.

| No. | Check | Scope | Counts toward | Fault | Fix |
|---|---|---|---|---|---|
| F1 | Indexed in Google | Page | Indexed, 4 | Crawled and not indexed | Improve or merge the page. Resubmitting alone rarely helps |
| F2 | Indexed in Bing | Page | Indexed, 4 | Never verified, or absent | Verify, submit the sitemap |
| F3 | Canonical points to itself | Page | Indexed, 4 | Points to a page without the answer | Correct it |
| F4 | Page is in the sitemap | Page | Indexed, 4 | Missing, while tags, authors and thank you pages are listed | Add the page, take the junk out |
| F5 | Ranks for its question, somewhere in the first five pages and ideally the first two | Page | Ranking, 4 | Nowhere | SEO work before AEO work |
| F6 | The page type matches what ranks | Page | Ranking, 4 | A product page set against a results page full of guides, or the reverse | Answer the question on the type of page people want |
| F7 | Title tag names the question or its answer | Page | Ranking, 4 | "Home", "Services", or the same title on several pages | Unique title in the buyer's words |
| F8 | Two or more relevant pages link to it in body text | Page | Ranking, 4 | Reachable only from a sitemap or a footer | Link from the hub and one related answer |
| F9 | One page per question | Site | No clash, 2 | Two or more pages answer it with different facts | Keep the strongest, fold the others in, redirect |
| F10 | Tag, category and author archives do not outrank the answer page | Site | No clash, 2 | An archive of excerpts ranks in its place | Write a real introduction on the archive or keep it out of the index |

## 3. Answer structure

Score each page with the ten point list in `checklist.md`. Then run these lines, which explain why a point was lost and catch what the ten points do not.

**The top of the page**

| No. | Check | Fault | Fix |
|---|---|---|---|
| S1 | The page can be summed up in one sentence, and that sentence is on it | You have to assemble the answer from three places | Write the sentence, place it first |
| S2 | The opening says who the answer applies to | True for "everyone", so useful to nobody | Put the condition in the same sentence |
| S3 | The first screen holds text and not only a picture, a slogan and a button | The H1 is a slogan and the first fact is two screens down | Keep the slogan as a line of design. Make the H1 name the subject |
| S4 | The summary agrees with the opening answer and the body | Two different numbers | Correct the wrong one and check where it came from |
| S5 | The meta description agrees with the page | Old price or old offer | Rewrite from the opening answer |

**The sections**

| No. | Check | Fault | Fix |
|---|---|---|---|
| S6 | Each H2 asks one question | "Cost and benefits of" holds two | Split |
| S7 | Headings run in order, with no level used for its looks | A bold paragraph serves as a heading, or H4 follows H1 | Use the real level and style it separately |
| S8 | No two headings on the page would get the same answer | "Why choose us" and "Our advantages" | Merge |
| S9 | The unit, currency, place and year sit beside each figure | "From 49" | "$49 a month in the US, as of [month year]" |
| S10 | Terms the buyer may not know are explained where they first appear | Trade words or initials with no meaning given | Six words in brackets are enough |
| S11 | A yes or no question gets a yes or a no | "Many people ask whether" | Say yes or no, then the condition |
| S12 | The limit is stated | No line says when the advice fails or who should not buy | One sentence, naming a real case |
| S13 | Instructions are numbered steps, one action each | A paragraph with "then" in it four times | Ordered list, verb first |
| S14 | Comparisons and price lists are real HTML tables with a header row | A picture, or a grid of styled boxes that reads as loose words | A plain table with units in the header |
| S15 | Each table row makes sense without its neighbours | Ticks and crosses with no words, merged cells, "same as above" | Write the value in the cell |
| S16 | Icons and stars have words beside them | A row of green ticks that reads as nothing in text | Add the word |

**Patterns across pages**

| No. | Pattern | What it tells you | Do |
|---|---|---|---|
| S17 | Every page opens with a warm up | A house style problem | Fix the writing brief, not only the pages |
| S18 | Label headings on one template | The template prints them | One developer fix covers many pages |
| S19 | Good answers sitting low on the page | Written to keep people scrolling | Move answers up |
| S20 | Sections over about 250 words under one heading | Two questions share a heading | Split them |
| S21 | Very short sections with no condition or number | Nothing to quote | Add the fact, not more words |
| S22 | The same block of text on many pages | Location or product pages built by swapping one word | Keep one general page. Give each of the others something only true there |
| S23 | A block of text that belongs to another page or another brand | Copied template | Rewrite, then search the site for the same line |

## 4. Evidence

| No. | Check | Points | Fault | Fix |
|---|---|---|---|---|
| E1 | Most sections hold a number, threshold, time frame or named condition | Specific, 6 | General advice that any site could print | Add the figure the business knows |
| E2 | Each figure says what was measured, on what and when | Specific, 6 | "Lasts 10 hours" with no conditions | Name the setting, the sample and the date |
| E3 | At least one fact per page found nowhere else, with sample and period | Original, 6 | None on any page | Run `information-gain` |
| E4 | First hand proof, such as own photos, a worked example or a test | Original, 6 | Stock pictures and a rewrite of the top results | Photograph the work, describe one real job |
| E5 | Outside facts name the source and year in the sentence and link to the original | Sources, 2 | "Studies show", or a link to another blog quoting it | Find the original, or cut the claim |
| E6 | Cited links still open and still say it | Sources, 2 | Dead link, or a page that says something else | Replace the source or remove the claim |
| E7 | A visible updated date matches the markup and a real change | Dates, 2 | No date, or a date that moves with no change in the text | Show the real one |
| E8 | Nothing on the page has gone out of date | Dates, 2 | "This year", a past event in the future tense, a retired product | Write the year, remove the rest |
| E9 | A real author or reviewer with a page that proves the experience | People, 4 | "Admin", "Team", or a person who cannot be found anywhere | Name the real person. Never invent one |
| E10 | The author's experience fits this subject | People, 4 | One person signs articles on tax, roofing and nutrition | Name who really wrote or checked each |
| E11 | Quoted customers can be traced to a real job, order or review | People, 4 | First name and a stock face | Ask for the record. Remove it if there is none |

**Claims that need a second look every time**

| No. | Claim | Ask | If there is no answer |
|---|---|---|---|
| E12 | First, best, leading, number one | Who says so, when, among whom | Cut, or replace with the fact behind it |
| E13 | Round numbers such as "thousands of customers" | Counted how, up to what date | Give the real count and date |
| E14 | Health, safety, legal and savings claims | Which study, rule or calculation | Remove first, discuss after |
| E15 | A comparison with a named competitor | Which page of theirs, checked when | Add source and date, or drop the row |
| E16 | Awards and certificates | Which body, which year, where it can be looked up | Remove |
| E17 | "Up to" and "from" figures | How many buyers really get that figure | Give the typical case |
| E18 | Guarantee wording | Where are the terms, and do they match | Link the terms and quote the main limit |
| E19 | Years in business | Does it agree with the founding year in the registry and in the markup | List all versions, ask |

## 5. Entity and reputation

| No. | Check | Points | Fault | Fix |
|---|---|---|---|---|
| B1 | Home, about, footer, markup and main profiles say the same thing in close wording | Description, 5 | Category or audience differs between places | `entity-building` |
| B2 | The home page says what the business is in one plain sentence | Description, 5 | "We help you thrive" and nothing else | Name, category, audience, place |
| B3 | One name is used, with the legal name explained once | Description, 5 | Three spellings, or the product name used as the company name | Choose one and state how the others relate |
| B4 | Name, address, phone, founding year and founder agree everywhere | Details, 4 | Any variant | List all variants, ask which is right |
| B5 | Organization markup lists official profiles, and each links back | Details, 4 | Dead, missing or unofficial profiles | `aeo-schema` |
| B6 | The about page names real people and says how to reach them | Details, 4 | No names, a form and no address | Add names, roles and one direct contact |
| B7 | Named and described on several sites the brand does not control, some within the last year | Mentions, 6 | Only its own pages and paid listings | `brand-mentions` |
| B8 | Those descriptions match what the business does today | Mentions, 6 | Directories list a closed branch, an old service or a former owner | Correct the largest first |
| B9 | Recent reviews on a platform that checks them, answered by the business | Mentions, 6 | None, very old, or copied to the site with no source | Ask real customers, within the platform's rules |
| B10 | The review text mentions what the business wants to be known for | Mentions, 6 | "Great service" forty times | Reply to reviews by naming the job that was done. Do not ask for particular content where the platform forbids it, as Google does. Never supply the wording |
| B11 | A search for the name shows this business | Mentions, 6 | Another firm, a person or a common word | Add the category to the name everywhere, then `entity-building` |

Search for the brand name with its category, with "reviews" and with "alternatives". Read the first page of each. Copy the sentence each result uses to describe the brand, because the differences between those sentences are the finding.

## 6. Measurement

| No. | Check | Points | Fault | Fix |
|---|---|---|---|---|
| M1 | 20 or more questions, three or more engines, repeated runs, written conditions | Baseline, 5 | One screenshot, or nothing | `ai-visibility-baseline` |
| M2 | Cited and named are logged apart | Baseline, 5 | One "visibility" figure from a tool nobody can explain | Log the two in their own columns |
| M3 | AI assistants grouped apart from other referrals | Segment, 3 | Visits buried in Referral | `citation-tracking` |
| M4 | A sale or lead from that group can be seen | Segment, 3 | Visits only | Add the group to the conversion report |
| M5 | New customers are asked how they heard of the business | Segment, 3 | No field, or a list with no AI option | Add the option to the form and the phone script |
| M6 | A date and a named person for the next run | Date, 2 | Nobody owns it | Set both |

## 7. Hidden places

These carry no points of their own. A fault here lowers the area it belongs to.

| No. | Place | Look for | Area |
|---|---|---|---|
| H1 | Accordions, tabs, "read more" | The best answer folded away, or text loaded only on click | 1 and 3 |
| H2 | Meta, social and schema descriptions | An old price, offer or category | 4 and 5 |
| H3 | Image alt text and file names | Another product, another firm's name, a keyword list | 4 |
| H4 | Text inside images | Prices, sizes and charts that exist nowhere as text. Compare each figure with the page | 3 and 4 |
| H5 | Old press releases, PDFs and dated pages that still load | Facts since replaced | 4 and 5 |
| H6 | Header, menu and footer text | One wrong line repeated on every page | 5 |
| H7 | Help centre, status page and community | Contradictions with the sales pages | 4 |
| H8 | App store and marketplace listings | Launch day wording | 5 |
| H9 | Author pages | 404, empty, or "admin" | 4 |
| H10 | Translated pages | Last year's price, or a sentence left in the first language | 4 |
| H11 | A second, mobile only copy of a block | Old wording that nobody sees on a desktop | 4 |
| H12 | llms.txt when there is one | Old facts and cart or account links | 4 |
| H13 | Staging and test copies of the site | Indexed duplicates with old facts | 2 |
| H14 | 404 and thank you pages | Indexed | 2 |

## Quirks worth knowing

- A page can rank first and never be cited, when its answer is spread over six paragraphs. Ranking and quoting are different tests.
- Asking an assistant "why don't you cite us" gives a plausible story, not evidence. Use what it cites, not what it says about itself.
- The same question asked twice can return different sources. Never report a single run as a fact about the engine.
- Site templates often print the author and date in the markup and not on the page. Check both.
- Editing a page builder's visible text may leave the old wording in a mobile only copy of the same block. Search the source for the old phrase after a fix.
- A site search for an exact old phrase, in quotation marks, finds more forgotten pages than a crawl of the menu does.
- When a script reports zero headings, look for headings built as styled paragraphs before you write "no headings".
- Save the pages on the day of the audit. Owners start fixing things as soon as they read the first finding, and the quote then has no page behind it.
