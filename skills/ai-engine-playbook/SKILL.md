---
name: ai-engine-playbook
description: Work out what is different about getting cited in one named AI engine, covering where ChatGPT search, Perplexity, Google AI Overviews, Google AI Mode, Gemini, Microsoft Copilot and Claude each find their pages, which crawler and index to check first, what each engine tends to cite and how to measure it. Use when asked how to rank in ChatGPT, how to show up in Perplexity, how to appear in Google AI Overviews or AI Mode, how to get into Copilot, Gemini or Claude answers, why a brand shows in one AI engine and not in another, how to opt out of AI Overviews, or which AI engine to work on first.
metadata:
  version: 1.0.0
---

# AI engine playbook

Most of the work is the same for every engine. The page must be reachable, the answer clean, the proof real and the brand vouched for by others. What differs is where each engine gets its pages. A brand that shows in one engine and not in another usually has a gap in that engine's supply of pages, not in its content.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Name the engine and the questions.** Which engine, which questions, and what the person sees there today. If nobody has looked, run `ai-visibility-baseline` for that engine first.
2. **Choose the engine to start with** when the person asks. Use their own numbers, which means the AI referral segment from `citation-tracking` and where their buyers say they ask. With no numbers, start with Google's AI features when the site already ranks in Google, because that work builds on what the site has.
3. **Check that engine's supply line.** Each engine draws on its own crawler, a search index, or both. The table in `references/engines.md` lists them. Confirm the site is allowed, fetched and indexed there before any content work. A site that Bing has not indexed is a common reason a brand is missing from the assistants that build on Bing.
4. **Read what the engine cites now.** Run the questions in that engine and list the cited pages by type, such as brand sites, review sites, forums, videos, news and reference sites. The mix shows whether the gap is on the site or off it. If you cannot run the engine, hand over the exact prompts and mark the step "not checked".
5. **Fix the gap in this order.** Supply first, with `ai-crawler-access`. Then the answer on the page, with `answer-block-rewrite` or `answer-first-writing`. Then identity, with `entity-building`. Then the third party sources this engine cites, with `brand-mentions`.
6. **Measure in that engine only.** Same questions, same conditions, compared month to month with `citation-tracking`. A gain in one engine says nothing about another.

## Output format
A one line verdict that names the gap for that engine. Then the supply line table with the columns check, result and fix. Then what the engine cites now for the person's questions, or "not checked". Then the fix list in order with the skill for each. Then how the result will be measured.

## Rules that matter
- Engine habits change. Every line in the reference is dated, and what an engine tends to cite is a practitioner estimate. The engine's own answers to the person's questions outrank the reference.
- Never promise placement in any engine.
- One good page serves every engine. Do not build a separate page or an AI only version for each one. Google says its AI features need no special markup or rewriting.
- Leaving Google's AI features is done with snippet controls, never by blocking Googlebot. Say what else the control removes before the person applies it.
- Hidden text, planted mentions and other engine specific tricks get one plain warning. The client decides.
