---
name: aeo-audit
description: Audit a whole site for answer engine optimization and AI search readiness, scoring access, answer structure, evidence, entity clarity, off site reputation and measurement, then rank every fix by impact and effort. Use when asked for an AEO audit, GEO audit, AI SEO audit, LLM SEO audit, AI search audit or AI visibility audit, why a brand is not cited by ChatGPT, Perplexity, Claude, Gemini or Google AI Overviews, how ready a site is for AI answers, or where to start with answer engine optimization.
metadata:
  version: 1.0.1
---

# AEO audit

An answer engine cites a passage, not a page. It needs to reach the page, find a clean answer, trust the source and recognise the brand. The audit checks those four things in that order, because a later fix is wasted while an earlier one fails.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Inputs
The domain, the business in one line, and five to twenty questions a buyer would ask an assistant. Search Console and analytics access help. With no question list, draft one from the home page and services pages and say it is a draft.

## Six areas, in order
1. **Access.** Run `ai-crawler-access`. Any search agent blocked or any key page served only by JavaScript is a critical finding.
2. **Organic floor.** Answer engines mostly pull from pages that already rank or are at least indexed. Pages for the target questions that are not indexed, or rank nowhere, need SEO work before AEO work.
3. **Answer structure.** Sample the five pages that should answer the target questions. Check that the first sentence answers, headings are questions in the buyer's words, each section stands alone, and there is an FAQ block. Score each page with the checklist in `references/checklist.md`.
4. **Evidence.** Count the specific claims, original numbers, named sources, dates and named authors on those pages. A page made of general advice has nothing to cite.
5. **Entity and reputation.** Is the brand described the same way on the site, its profiles and third party pages? Does it have consistent organisation details, `sameAs` links and real reviews? Hand depth to `entity-building` and `brand-mentions`.
6. **Measurement.** Is there a baseline of answers across engines and an AI referral segment in analytics? If not, set one up with `ai-visibility-baseline`.

## Scoring
Each area scores 0 to 5 with the reason. The weakest area caps the result, so report it first. Each finding gets impact (high, medium, low), effort (hours, days, weeks) and an owner type (developer, writer, marketer).

## Output format
A one paragraph verdict with the weakest area named. Then the score table. Then the fix list sorted by impact over effort, with the skill that handles each fix. End with what was not checked.

## Rules that matter
- Never promise citations or a share of answers. Engines change their answers run to run.
- Evidence beats opinion. Quote the robots.txt line, the heading, the missing claim.
- A finding is specific and checkable. "Improve content" is not a finding.
- Risky tactics such as fake reviews or planted forum posts get one plain warning. The client decides.
