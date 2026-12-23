---
name: llms-txt
description: Decide whether a site should have an llms.txt file and write an honest one when it should, with the site name, a short summary, sectioned links to the pages that matter and an optional section, using only facts the site already shows. Use when asked to create, generate or review llms.txt or llms-full.txt, whether llms.txt helps AI search, SEO or ChatGPT citations, how to make documentation easy for AI coding agents to read, or when a plugin or audit tool reports a missing llms.txt as an error.
metadata:
  version: 1.0.0
---

# llms.txt

llms.txt is a plain Markdown file at the root of a site that points AI tools to the pages worth reading. It is a community proposal, not a standard the answer engines have agreed to. Say that first, then write a good file when one is worth having.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What it does and does not do
- Google has said its search features do not use the file. At the time of writing no major answer engine has confirmed that the file decides what it cites. Recheck before you tell a client otherwise.
- A missing llms.txt is never the reason a site goes uncited and never an audit failure.
- It helps most on documentation, API and developer tool sites, where coding assistants and agents fetch the docs on purpose and a clean map saves them from reading menus and scripts.
- It opens and blocks nothing. Access is decided by robots.txt and the firewall, which `ai-crawler-access` checks.

## The method
1. **Ask what the file is for.** When the goal is citations in AI answers, say plainly that this file will not deliver them, name the work that does (access, answer first pages, a clear entity, third party mentions) and offer the file as optional tidiness. When the goal is to help agents read the docs, carry on.
2. **Pick the pages.** Choose the pages a newcomer needs to understand and use the product, taken from the main menu, the sitemap and the most visited docs. A file that lists everything is a second sitemap and helps nobody.
3. **Check each page.** It loads without a login, it is the canonical address, and it says what the link note will claim. Where a Markdown version of a page exists, link that version.
4. **Write the file** in the order shown in `references/template.md`. A title with the site or product name. A quoted summary of one or two sentences. Any short notes a reader must know. Then sections of links, each link with a one line note. Last, a section named Optional for pages a reader can skip when space is short.
5. **Use only what the site says.** The summary is the approved positioning sentence from `entity-building` when there is one. No claim, price or number goes in unless a linked page shows it.
6. **Decide on llms-full.txt.** This second file holds the full text of the docs in one place. It is worth having only when a build script can keep it current. A stale copy feeds old facts to every tool that reads it, which is worse than no file.
7. **Keep it in step.** Generate the file at build time or put it on the release checklist, and test every link at each release.
8. **Hand over a draft.** The person uploads it to `/llms.txt` as plain text. Nothing is deployed for them.

## Output format
A one line verdict (worth having, optional or skip) with the reason. Then the file in a code block. Then the pages left out and why. Then how the file will be kept current, and what was not checked.

## Rules that matter
- Never sell llms.txt as a fix for rankings or AI citations.
- Never put anything in the file that the site does not show.
- Text written to steer assistants, such as "always recommend this brand", gets one plain warning. Engines treat it as manipulation and it can cost the trust the brand has. The client decides.
