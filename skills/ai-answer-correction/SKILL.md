---
name: ai-answer-correction
description: Fix wrong, outdated or harmful things AI assistants say about a brand, such as old prices, discontinued products, wrong locations, confused competitors or false claims, by tracing the source, correcting it on the site and third party pages, adding corroboration and rechecking per engine. Use when ChatGPT, Perplexity, Gemini, Claude, Copilot or Google AI Overviews state something false about a company, mix it up with another brand, show outdated information, or when asked how to correct an AI answer or AI hallucination about a business.
metadata:
  version: 1.0.0
---

# AI answer correction

An assistant repeats what its sources say, or what it learned in training. You cannot edit the answer. You can fix the sources it reads, add enough agreeing sources that the right fact wins, and use the feedback routes each engine offers.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Capture the error.** Engine, exact question, exact wrong words, date, and whether a source was linked. Run it two or three times to see if it is stable.
2. **Write the correct fact** in one sentence, with proof the person can confirm.
3. **Trace the source.** Open the cited pages. Search for the wrong fact in quotes. Check old pages on the brand's own site, old press releases, directory listings, review site profiles and competitor comparison pages. No cited source and a stable error usually means training data, which changes slowly.
4. **Fix owned sources first.** Update or redirect old pages, remove the wrong fact from FAQs, markup and PDFs, and state the correct fact clearly on the page that answers the question, with a visible updated date.
5. **Fix third party sources.** Draft correction requests for directories, review profiles, partners and publishers. Update every profile the brand controls.
6. **Add corroboration.** Publish the correct fact in a way others will repeat, such as a pricing page, a changelog or announcement, a press note or an FAQ answer. Several independent sources saying the same thing outweigh one old page.
7. **Use engine feedback routes** where they exist, such as the thumbs down and feedback form on the answer. Treat these as a signal, not a fix.
8. **Recheck on a schedule.** Answers drawn from live search usually change sooner once the sources change. In our experience this varies, so treat any timing as a practitioner estimate and recheck. Answers drawn from training data may wait for a new model version. Log each recheck.

## Output format
An error log row per wrong answer with the date it was seen, the engine and the exact wrong claim, the traced source, the fix list split into owned and third party, drafted correction requests, and the recheck dates.

## Rules that matter
- Fix the source, never argue with the engine.
- Draft every outreach for the person to send.
- Harmful false claims about safety, legal status or people are worth noting to the person as a possible legal matter. Say so plainly and do not give legal advice.
