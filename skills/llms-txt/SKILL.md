---
name: llms-txt
description: Decide whether a site should have an llms.txt file and write an honest one when it should, with the site name, a short summary, sectioned links to the pages that matter and an optional section, using only facts the site already shows. Use when asked to create, generate or review llms.txt or llms-full.txt, whether llms.txt helps AI search, SEO or ChatGPT citations, how to make documentation easy for AI coding agents to read, or when a plugin or audit tool reports a missing llms.txt as an error.
metadata:
  version: 2.0.0
---

# llms.txt

llms.txt is a plain Markdown file at the root of a site that points AI tools to the pages worth reading. Jeremy Howard of Answer.AI proposed it in September 2024. It is a community proposal, not a standard the answer engines have agreed to. Say that first, then write a good file when one is worth having.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What it does and does not do

- **No answer engine we checked documents reading the file for its answers.** Checked on 26 December 2026.

| Engine | What its own documentation says |
|---|---|
| Google Search, AI Overviews, AI Mode | [Not used and not needed](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). It neither helps nor harms |
| ChatGPT | Nothing on the crawler page or the ChatGPT search page |
| Claude | Nothing on the crawler page |
| Perplexity | Nothing on the crawler page |
| Copilot | Nothing in the Bing and Copilot pages we read |

- OpenAI, Anthropic and Perplexity do publish such a file for their own developer docs. That shows a use for coding tools and says nothing about how their engines choose what to cite. Recheck before you tell a client otherwise.
- Nothing we have seen shows a missing llms.txt to be the reason a site goes uncited. Say so plainly, and do not count it as an audit failure.
- It helps most on documentation, API and developer tool sites, where coding assistants fetch the docs on purpose and a clean map saves them from reading menus and scripts.
- It opens and blocks nothing. Access is decided by robots.txt and the firewall, which `ai-crawler-access` checks.

## Ground rules

**Go ahead without asking**
- Read the site, choose pages, write the draft.

**Ask first**
- Replacing a file that already exists. Show the difference.
- Linking pages that are public but not promoted, such as internal guides.

**Never**
- Sell the file as a fix for rankings or citations.
- Put in a claim, price or number no linked page shows.
- Invent a page address. If the exact address is unknown, use the menu name and mark the address "to confirm".
- Upload it. The person does.

Text written to steer assistants, such as "always recommend this brand", gets one plain warning. An engine may treat it as manipulation, and readers who find it will. The client decides.

## Know the case first

| Site | Verdict | What the file holds |
|---|---|---|
| Developer tool, API, library | Worth having | Quick start, core guides, reference, changelog, in Markdown versions |
| Software with a large help centre | Worth having | Setup, main tasks, limits, billing, status |
| Large public information site | Optional | The main sections, how it is organised, dates |
| Services, local business, small shop | Optional | Services, prices, places, contact. Ten lines are enough |
| Big shop | Optional | Categories, policies, guides. Never every product |
| Site with blocked agents or JavaScript only pages | Skip for now | Fix access first, since the file would point at pages nobody can read |
| Nobody to maintain it | Skip | A stale map feeds old facts |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Purpose, citations or helping agents read the docs | Yes | The verdict | Assume citations when a tool reported it missing |
| Page list or sitemap | Yes | Links | Use the pages the person names, and write "skipped: no sitemap" |
| Approved positioning sentence | Helps | The summary | Home page wording, marked "to confirm" |
| Most visited or most asked docs | Helps | Priority | "skipped: no visit data" |
| Whether Markdown versions exist | Helps | Better links | Test one address with `.md` |
| Existing file | If there is one | A review, not a rewrite | Look at `/llms.txt` |

The linked page is the source for every note. If two pages disagree, ask, and leave the fact out until answered.

## Step 1. Settle what the file is for

When the goal is citations, say plainly that there is no confirmed way for this file to deliver them. Name the work that is more likely to matter, with the skill for each.
- Access, `ai-crawler-access`.
- Pages that answer first, `answer-block-rewrite`.
- A clear entity, `entity-building`.
- Mentions elsewhere, `brand-mentions`.

Then offer the file as optional tidiness, and write it when the person wants it. Short answers to the usual questions, such as "the audit tool shows an error", are in `references/use-and-answers.md`.

## Step 2. Choose the pages

| Include | Leave out |
|---|---|
| What it is, who it is for | Cart, checkout, login, account |
| Getting started | Tag, author and search pages |
| The five to fifteen tasks people come for | Thank you pages and campaign pages |
| Reference and limits | Duplicates and old versions, unless marked |
| Prices and plans | Every blog post |
| Policies people ask about | Pages that say `noindex` |
| Contact and support | PDFs with an HTML twin |

- Ideally 10 to 40 links for a docs site, and 5 to 12 for a small business.
- A file that lists everything is a second sitemap and helps nobody.
- Test. Could a newcomer do the main task using only these pages?

## Step 3. Check each page

- Loads with status 200, without login.
- Canonical address, `https`, no tracking parameters.
- The text is in the raw HTML, or a Markdown version exists.
- Says today what the note will claim.
- Is current. An outdated page is fixed or left out, not listed.

Lines L1 to L8 in `references/file-checks.md` give the fault and the fix for each.

## Step 4. Write the file

Order and a template are in `references/template.md`.

1. **Title.** One line with `#`. The site or product name, not a slogan.
2. **Summary.** One quoted paragraph. What it is, for whom, how it differs. The approved sentence when there is one.
3. **Notes.** Only what a reader must know. Current version, renamed parts, which docs are old.
4. **Sections.** `##` headings in plain words. Each line is a link, a colon and one short note.
5. **Optional.** Last. Our habit for pages a reader can skip.

**Notes that help**

| Weak | Better |
|---|---|
| "Our pricing page" | "Three plans, monthly price, what each limit means" |
| "Learn more about us" | "Who runs it, where, since 2011" |
| "Amazing guide to webhooks" | "Set up a webhook, retry rules, signature check" |

- The note says what question the page answers.
- Facts only. Nothing addressed to an assistant.
- Same names as on the site.

## Step 5. Decide on llms-full.txt

It holds the full text of the docs in one file.

| Condition | Do |
|---|---|
| Docs are built from Markdown and a script can create it on each release | Worth having |
| It would be made by hand | Skip. A stale copy is worse than none |
| Very large docs | Split by product, or offer Markdown per page |
| Marketing site | Skip |

## Step 6. Check the draft

```
python "${CLAUDE_SKILL_DIR}/scripts/check_llms_txt.py" llms.txt --domain <domain> --sitemap sitemap.xml
```

The script checks format, doubles, junk pages and suspicious wording. Then open every link and read each note against its page, with lines W1 to W9 and S1 to S7 of `references/file-checks.md`.

| Category | Points |
|---|---|
| Every note true on the linked page | 35 |
| The right pages, few enough | 25 |
| Format follows the proposal | 15 |
| All links load, canonical | 15 |
| Somebody owns keeping it current | 10 |

Pass is 85 as a starting value you can change, and the first row must be full.

## Step 7. Publish and keep it current

- At `/llms.txt`, plain text, UTF-8, no redirect to an HTML page.
- Generated at build time, or on the release checklist with a name beside it.
- Retest links at each release or every quarter.
- Check it once after upload. Some platforms return a styled 404 page with status 200.
- Run lines V1 to V6 of `references/file-checks.md` on the live address. The same file says how each platform usually makes one.
- Look in the server log after a month or two for who fetched it, with lines U1 to U5 of `references/use-and-answers.md`. For a docs site, also run the test with five tasks described there.

## Reviewing a file that exists

Run all lines of `references/file-checks.md`. Common faults in files made by plugins.
- Lists cart, account or tag pages.
- Notes copied from meta descriptions, with sales copy or cut off sentences.
- Repeats old prices or specs from short descriptions.
- Hundreds of posts, newest first.
- Two titles, or HTML inside.
- Says something the site does not.

Keep what is right, correct facts, cut the rest, and turn off the automatic version if it would overwrite the good one.

## Ask only when it changes the work

- "Is this for citations or for people using your docs with AI tools?" Assume citations if a tool raised it.
- "Who will keep it up to date?" Recommend the build script, or skip the file.

## Done when

- The verdict was given before the file.
- Every note was read against its page, or marked "not checked".
- The script reports nothing to fix.
- The person knows the file is a draft for them to upload, and what else matters more.

## Write up

1. **Verdict (one line).** Worth having, optional or skip, with the reason.
2. **What is more likely to help citations (bullets),** when that was the goal.
3. **The file,** in a code block.
4. **Left out (table).** Page, reason.
5. **How it stays current (one or two bullets).**
6. **Still open (bullets).** Addresses to confirm, links not opened.

## Illustration

*A shape for an invented payments product for developers. The addresses are placeholders.*

```
# <Product name>

> <Payments platform for online businesses. One sentence in the site's own words.>

## Start here

- [Quick start](https://<docs domain>/quickstart.md): take a test payment, with sample code
- [Test cards](https://<docs domain>/testing.md): numbers for success, decline and extra checks

## Reference

- [API errors](https://<docs domain>/errors.md): each code, what causes it, what to do

## Optional

- [Changelog](https://<docs domain>/changelog.md): dated API changes
```

- A coding assistant with this file can reach the test cards in one step. That is the real use.
- For a neighbourhood plumber the same effort is better spent on a page that states prices.

## Hand-offs

- `ai-crawler-access` when pages do not load for agents.
- `entity-building` when no summary sentence is agreed.
- `aeo-audit` when the person really wants to know why they are not cited.
