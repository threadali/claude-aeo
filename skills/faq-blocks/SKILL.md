---
name: faq-blocks
description: Write FAQ blocks that AI engines can quote, each answer in four sentences or fewer with a direct answer, how it works, an optional brand point and a limit, scored before use. Use when asked to write FAQs for AEO, add an FAQ section to a page, write questions and answers for AI Overviews or ChatGPT, improve weak FAQ answers, or decide how many FAQs a page needs and how many should mention the brand.
metadata:
  version: 1.0.0
---

# FAQ blocks

A good FAQ answer is a ready made passage. One question, one complete answer, nothing that depends on the rest of the page. That is why engines quote them so often.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Pick the questions** from the fan-out sub questions the page body does not already cover, follow up questions people ask after reading the top pages, and real questions from support and sales. Keep only questions that pass both tests, a real person asks it and the page body does not already answer it. That usually leaves three to eight. Fewer than three is not worth a block, so fold them into the body. More than eight usually means the FAQ is repeating the body or drifting to another topic, so move the extra questions to the page that owns that topic.
2. **Balance them by where the reader is.** People reading an answer page mostly do not know the brand yet, so most questions are about the topic in general. Add a brand question (its price, its fit, how it compares) only when buyers really ask it, from support, sales or reviews. On a general answer page that is usually one or two. On a product or pricing page brand questions can be the majority. Never invent a brand question to fill a quota.
3. **Write each question** as one question in the buyer's words. Never two questions joined with "and".
4. **Write each answer in up to four sentences, one per job.** There are four jobs, so there are at most four sentences.
   - First, the direct answer. Start with yes, no or the fact.
   - Second, how or why it works.
   - Third, the brand point, only when it is genuinely relevant.
   - Fourth, the limit. When the answer does not apply.
   Aim for an answer you could read aloud in about 20 seconds, which is around 50 words. If it needs far more, the question is too broad, so split it.
5. **Score every answer** from 0 to 10 with two points each for standing alone, being reusable as written, neutral tone, explaining the mechanism, and stating the limit. Rewrite anything under 8.
6. **Mark it up** with FAQPage structured data when the visible text matches word for word. Hand this to `aeo-schema`.

## Output format
The FAQ as it will appear on the page, then a table with each question, its score and the reason for any lost points.

## Rules that matter
- No "it depends" as an answer. Say what it depends on and give the common case.
- No feature lists in answers. One point per answer.
- The same FAQ text pasted on many pages is duplicate content. Keep the core claim, vary the question and the wording.
