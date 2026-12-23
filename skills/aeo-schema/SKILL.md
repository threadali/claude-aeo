---
name: aeo-schema
description: Add structured data that helps AI engines identify the brand, the author and the answers on a page, using Organization, Person, Article, FAQPage, HowTo, Product and Dataset JSON-LD linked with ids and sameAs, while being honest that markup is a help and not a ranking lever. Use when asked for schema markup or JSON-LD for AEO or GEO, structured data for AI Overviews, ChatGPT or Perplexity, FAQ schema, author schema with sameAs, organization schema for a knowledge panel, or whether schema helps AI citations.
metadata:
  version: 1.1.0
---

# AEO schema

Structured data tells machines exactly who wrote a page, which organisation stands behind it and which text answers which question. Google says its AI features do not need special markup, and other engines read it in different ways. So treat it as clarity for every engine, plus rich result eligibility on Google for the types that still have one, never as the reason a page gets cited. The answer in the text does that.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Start with identity.** One Organization node, defined once on the home page with a stable `@id`, name, url, logo, a one sentence description in the brand's positioning words, and `sameAs` links to every official profile. Add Person nodes for real authors with `jobTitle`, `knowsAbout` and `sameAs` to their public profiles.
2. **Mark up the answer pages.** Article or BlogPosting with headline, author by `@id`, publisher by `@id`, datePublished and dateModified that match the visible dates.
3. **Mark up visible FAQs** with FAQPage when the question and answer text matches the page word for word. Use HowTo only for real step by step instructions. Google no longer shows FAQ or HowTo rich results (FAQ results stopped in May 2026), so this markup earns no extra space in Google. Its value is telling every engine which text answers which question. Never promise a rich result for it, and do not remove markup that matches the page.
4. **Mark up original research** with Dataset or Article plus a `citation` where the page cites sources, so the study is easy to identify and quote.
5. **Link everything** in one `@graph` with `@id` references. Templates are in `references/graph.md`.
6. **Validate** every block with a Schema.org validator, and with Google's rich result test for the types it still supports. Fix all errors. A page with broken markup is worse off than a page with none.

## Output format
The JSON-LD block per page type, a note of what each node does, and the validation result or "not validated".

## Rules that matter
- Mark up only what the visitor can see. Hidden FAQs in markup are a spam risk.
- The description in Organization uses the same positioning sentence as the site and profiles.
- Never invent ratings, reviews, credentials or `sameAs` profiles that do not exist.
- dateModified changes only when the content really changes.
