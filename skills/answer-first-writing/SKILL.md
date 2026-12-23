---
name: answer-first-writing
description: Write an article or page built to be quoted by AI answer engines, with the answer in the first sentence, a short summary, question headings that each stand alone, specific claims with proof, original information, an FAQ block and a natural product mention. Use when asked to write an AEO article, a GEO optimised blog post, content for AI search, content that ChatGPT or Perplexity will cite, an answer page, a page for Google AI Overviews, or to turn a fan-out map into a draft.
metadata:
  version: 1.0.1
---

# Answer first writing

Engines lift passages, not pages. Every section has to answer its own question in its first lines and make sense when read alone. Then it needs something worth citing, a fact the engine does not already have.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Inputs
The core question, persona, stage, the fan-out headings from `fan-out-map`, the language bank, and at least one piece of original information from `information-gain`. With no original information, stop and ask for it, or mark the draft "no original information, will struggle to be cited".

## Page order
1. **Title.** The question, or a direct answer to it, in the buyer's words.
2. **Summary.** Three to five bullets near the top, each a complete fact that works alone.
3. **Opening answer.** One sentence that fully answers the core question and says who it applies to. No warm up. Keep it short enough to read aloud in one breath, which in practice means about 20 to 40 words. An assistant that reads answers aloud or quotes one line needs the whole answer in that line. If the sentence will not fit, the question is really two questions, so split it.
4. **Proof.** Two or three short paragraphs that back the answer with a mechanism, a number or an example. No new topics.
5. **Cover sections.** One H2 per kept sub question. Each opens with a direct answer of two or three sentences, the answer and then the condition or number that makes it true. That is the smallest passage that is still right when quoted alone, and it usually lands between 30 and 70 words. Then how it works, then proof, then when it does not apply.
6. **FAQ.** The real questions the body does not already answer, written with `faq-blocks`. Usually three to eight.
7. **Next steps.** Three internal links to related answer pages and one factual product mention.

The section template is in `references/section-template.md`.

## Writing rules
- Sentences under 20 words on average. Paragraphs of two or three sentences.
- Name the subject in each section. No "it", "this" or "as mentioned above" pointing outside the section.
- Every section carries at least one specific claim, such as a number, a threshold, a time frame or a named source.
- Use tables for real comparisons with several options and attributes. Never for prose.
- Mention the product where it genuinely solves the point just made, about every second section, as a fact. "<Brand>'s <feature> does <mechanism>." Never "check out" or "best in class".
- Add at least one original visual, such as a chart, diagram or annotated screenshot, with descriptive alt text.
- Show a visible last updated date and a named author.

## Before you hand it over
Run the read alone test on each section. Cover everything above the section and read it. If it needs anything above to make sense, rewrite it. Then check the page against `aeo-audit`'s page checklist and report the score.

## Rules that matter
- No made up numbers, quotes or studies. Missing facts are marked "[fact needed]".
- A number you know from general knowledge, such as a code, a standard or a common rule of thumb, still needs its source named in the sentence. If you cannot name it, mark it "[source needed]" where it appears, not only in notes at the end.
- Never drop a guardrail to sound more confident.
- Nothing is published for the person.
