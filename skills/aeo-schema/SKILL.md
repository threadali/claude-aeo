---
name: aeo-schema
description: Add structured data that helps AI engines identify the brand, the author and the answers on a page, using Organization, Person, Article, FAQPage, HowTo, Product and Dataset JSON-LD linked with ids and sameAs, while being honest that markup is a help and not a ranking lever. Use when asked for schema markup or JSON-LD for AEO or GEO, structured data for AI Overviews, ChatGPT or Perplexity, FAQ schema, author schema with sameAs, organization schema for a knowledge panel, or whether schema helps AI citations.
metadata:
  version: 2.0.0
---

# AEO schema

Structured data tells machines who wrote a page, which organisation stands behind it and which text answers which question. Google says its AI features do not need special markup. How far other assistants use it when they write an answer has not been confirmed in public. So treat it as clarity about facts, plus rich result eligibility on Google for the types that still have one, and never as the reason a page gets cited. Our working view, to be tested on your own pages, is that the answer in the text matters far more.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Read the markup on every template and draft corrected blocks.
- Fill fields from what the page shows or the owner confirmed.

**Ask first**
- Replacing markup a plugin or theme prints. Two sources of the same type are worse than one thin one.
- Adding legal name, address, founder or phone that is not public on the site.
- Removing markup that earns a visible result today.

**Never**
- Mark up what the visitor cannot find on the page. Hidden FAQ text in markup is a spam risk.
- Add ratings or reviews with no real customers behind them, or your own rating of yourself.
- Invent a `sameAs` profile, a credential, a date or an author.
- Change `dateModified` when the content did not change.
- Promise a rich result or a citation from markup.

## Know the case first

| Site or page | Main types | Notes |
|---|---|---|
| Any home page | Organization (or a truer subtype), WebSite | The one place the Organization is defined in full |
| Local business with a door | The most specific LocalBusiness subtype | One per real location, with hours and coordinates |
| Service area business, no public address | Organization or the subtype, `areaServed`, no street address | Do not invent a location |
| Service page | Service, with provider by id | Offer only when a price is shown |
| Article or guide | Article or BlogPosting, Person, BreadcrumbList | |
| Author page | ProfilePage with Person as main entity | |
| Product page | Product with Offer | Variants belong in ProductGroup |
| Software | SoftwareApplication with Offer | Rating only from real users |
| Study or data page | Article and Dataset | Dataset only when data or a clear table is there |
| Visible FAQ | FAQPage, one per page | No rich result on Google any more. Clarity only |
| Step by step page | HowTo when steps are visible | Same. Understanding only |
| Video on page | VideoObject | Title, thumbnail, upload date, duration |

**What still shows as a rich result changes.** FAQ results stopped on Google in May 2026 and HowTo results earlier. Check Google's search gallery before telling anyone what they will see.

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Page source per template | Yes | What exists now | Ask for saved pages. "skipped: no page source" |
| Positioning sentence | Yes | Description of the brand | `entity-building`, or the home page wording marked "to confirm" |
| Official profile list | Yes | `sameAs` | Find them, and ask the owner to confirm each one |
| Author details | For articles | Person | "[author needed]" |
| Which plugin prints markup | Helps | Where to make the change | Look for plugin comments in the source |
| Search Console enhancement reports | Helps | Errors at scale | "skipped: no Search Console" |

The visible page is the truth for markup. If the page is wrong, fix the page first. If site and profile disagree on a fact, ask.

## Step 1. Record what exists

```
python "${CLAUDE_SKILL_DIR}/scripts/schema_check.py" home.html article.html product.html
```

Use one page per template, saved after scripts ran, and the raw version of one of them. Then read the blocks yourself.

| Check | Fault | Fix |
|---|---|---|
| Parses | A stray comma or quote | Correct the template, since it affects every page that uses it |
| One Organization | Two names, or two `@id` values | One id, `https://<domain>/#organization`, used everywhere |
| Type fits | LocalBusiness for a firm nobody can visit | Use the type that is true |
| Name | SEO title used as product or company name | The real name |
| Description | Old positioning | The current sentence |
| Dates | Markup date differs from the visible date | Print both from one field |
| Author | "admin", or the company as Person | The real person |
| `sameAs` | Dead, unofficial, or a share link | Official profile addresses only |
| Addresses | Staging domain, `http`, relative | Full live addresses |
| Doubles | Plugin and theme both print Article or FAQPage | Turn one off |
| Printed by script only | Missing from raw HTML | Print it on the server. Google can read it either way, other fetchers may not |

This table is the quick pass. The full one is `references/checks.md`, with 75 numbered lines in nine groups. Run G and V on every template, I on the home page, and the group that matches the page (P and A for articles, F for questions, O for products, L for services and places, D for data, video and software). Quote the line number in each finding.

Before you draft anything, find what prints the block. `references/platforms.md` says where each common platform keeps it, how to choose between two printers, and how to roll a change out and back.

## Step 2. Build identity once

- **Organization** on the home page with `@id`, name, url, logo, description, `sameAs`. Add `legalName`, `foundingDate`, `founder` and `contactPoint` when public.
- `logo` is a real image address on the same site, readable by crawlers.
- `sameAs` holds pages that are about this organisation. Main social profiles, registry entry, Wikidata item if one exists. A review profile about this organisation alone is fine, and Google's own guidance allows it. A list with other firms on it is not.
- **WebSite** with publisher by id.
- Other pages refer to the Organization by `@id`. They do not repeat it with small differences.
- **Person** for each real author, on the bio page, with `@id`, `jobTitle`, `worksFor`, `knowsAbout` and `sameAs`. `knowsAbout` lists topics the person has published or worked on, ideally three to six.

## Step 3. Mark up the page types

Copy the pattern from `references/graph.md`, fill it, and delete what you cannot fill truthfully.

| Type | Fields that carry meaning | Common mistake |
|---|---|---|
| Article | headline equal to the visible title, author by id, publisher by id, both dates, image, `about` | Marking a sales page as Article |
| FAQPage | Question and full answer, word for word | A shortened answer |
| Product | Real name, brand, sku, gtin when it exists, image, Offer | Rating copied from another site |
| Offer | Price as a number, currency, availability | Old price after a sale |
| Service | Provider by id, `areaServed`, `serviceType` | A list of towns nobody serves |
| Dataset | What was counted, sample in the description, period, creator, licence | No method on the page |
| BreadcrumbList | Same path as the visible one | Broken order numbers |

- Text inside a closed accordion counts as visible, because the reader can open it. Text that exists only in markup does not.
- Where the page cites a source, `citation` may name it. Use it for studies, not on every link.
- `about` and `mentions` may point to a Wikidata or Wikipedia address when a term is easily confused with another.

## Step 4. Link it

One `@graph`, joined by `@id`.

| From | Property | To |
|---|---|---|
| Article | author | Person |
| Article | publisher | Organization |
| Person | worksFor | Organization |
| WebSite | publisher | Organization |
| Product | brand or manufacturer | Organization or Brand |
| Dataset | creator | Organization |
| WebPage | mainEntity | What the page is about |

Ids are stable addresses, not titles. They stay the same when the page is edited.

## Step 5. Validate

1. Run the script again on the new pages. No errors.
2. Schema.org validator, for every type.
3. Google's Rich Results Test, only for types it still supports. "No items detected" for FAQ is expected.
4. View source on the live page, to see that no plugin added a second copy.
5. Read each value against the visible page once more.
6. Fetch three live pages per template while logged out, after the cache was purged.

A block that does not parse is ignored, and one with wrong values spreads them. If you could not validate, write "not validated".

## Fix order

1. **Minutes.** Turn off a duplicate, correct the name, remove a fake rating, fix a date.
2. **Hours.** Organization with ids, author pages, corrected Article template.
3. **Days.** Product or Service templates, `sameAs` clean up across profiles.
4. **Needs approval.** Removing a plugin's markup, publishing private details, any rating.

## Score per template

| Category | Points | Full marks |
|---|---|---|
| Valid | 25 | Parses, no errors in either validator |
| True | 30 | Every value matches the page and the facts |
| Linked | 20 | Ids resolve, one Organization |
| Complete enough | 15 | The fields that carry meaning are filled |
| Right type | 10 | Fits the page |

Pass is 85 as a starting value you can change, and "true" must be full. Anything invented scores the template zero.

## Look where a careless pass does not

- Product templates that carry the last theme's demo brand.
- The markup description on category pages, often years old.
- Hours in markup after a holiday change.
- Event, job or offer markup after the end date.
- Translated pages with English markup.
- Tag managers that inject a second Organization.
- Markup on pages that say `noindex`.

## Ask only when it changes the work

- "Are these all your official profiles?" Always, before `sameAs`.
- "Is this the legal name?" Only when it differs from the brand.
- "Who wrote this page?" Recommend the person who knows the subject.

## Done when

- Every line in the groups that apply has a mark, and "not checked" lines are listed with the reason.
- One system prints each type, and you can name it.
- Each template has one clean graph, validated, or marked "not validated".
- One Organization id appears across all pages tested.
- Every FAQ entry matches the page word for word.
- Requests for fake ratings or hidden questions were declined once, with the reason and what to do in their place.
- The live source was checked after the change.

## Write up

**What markup will and will not do here (two lines).**

**What exists (table)**

| Template | Types now | Errors | Keep, fix or remove |
|---|---|---|---|

**Findings (bullets).** Exact wrong value, page, right value.

**The blocks,** one per page type in code, each with a line saying what every node does.

**Actions (table)**

| No. | Action | Where | Effort | Expected effect | Needs approval |
|---|---|---|---|---|---|

**Validation result, and still open (bullets).**

## Illustration

*Quillstone Toys Ltd, an invented company with a brand called Quillstone, to show how one entity is linked.*

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {"@type": "Organization", "@id": "https://quillstone.example/#organization", "name": "Quillstone Toys Ltd",
     "url": "https://quillstone.example/", "description": "<one approved sentence>",
     "sameAs": ["<official profile url>"]},
    {"@type": "Article", "@id": "https://quillstone.example/<slug>#article", "headline": "<visible title>",
     "publisher": {"@id": "https://quillstone.example/#organization"}}
  ]
}
```

- The company is "Quillstone Toys Ltd". "Quillstone" is the brand. Mixing the two is a common entity mistake for firms whose product name is better known.
- The article points at the company by id and does not describe it again.
- No rating appears, because nothing on this page shows one.

## Hand-offs

- Conflicting facts or an unclear description to `entity-building`.
- FAQ text to `faq-blocks`, dates and headings to `answer-block-rewrite`.
- Study pages to `information-gain` for the method and sample.
