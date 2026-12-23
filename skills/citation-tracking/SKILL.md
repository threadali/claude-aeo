---
name: citation-tracking
description: Track AI citations and mentions over time and report them in plain language, with a monthly rerun of the question set, share of voice per engine, primary versus supporting citations, AI referral traffic in analytics, AI impressions in Search Console, and a fix list for lost citations. Use when asked to monitor AI visibility, track brand mentions in AI answers, report on AEO or GEO results, track ChatGPT or Perplexity citations, measure AI referral traffic in GA4, explain why a citation was lost, or build an AI search dashboard.
metadata:
  version: 1.0.1
---

# Citation tracking

Answers change week to week, so one good screenshot proves nothing. Tracking means the same questions, the same conditions, every month, plus the traffic that AI answers send.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Rerun the baseline** from `ai-visibility-baseline` monthly, same questions, same conditions, two or three runs each.
2. **Classify each citation.** Primary means the brand is the main answer or the first source. Supporting means one of several sources. Mention means named without a source link. Track primary share as the main quality measure.
3. **Compare with last month.** For each question and engine, mark gained, held, lost or new competitor. Separate weak answer questions from strong ones, because strong ones move slower.
4. **Measure traffic.** In analytics, a segment of sessions whose referrer is an AI assistant (see `references/referrers.md`). Report sessions, engaged sessions and conversions. In Search Console, report AI feature impressions where the report is available, and say clearly that it shows impressions and not clicks.
5. **Diagnose every lost citation.** Read the passage that replaced yours. Name the one gap, such as a fresher date, a specific number, a clearer first line or a question you do not cover. Hand the fix to `answer-block-rewrite`.
6. **Set expectations by engine.** Timing varies a lot. In our experience Perplexity, which searches live, reflects changes sooner than Google AI features, and answers built on a model's training change only with new model versions. These are practitioner estimates, not measured figures, so set the expectation as a range to recheck, not a promise.

## Output format
A one page report. First the conclusion in two lines. Then share of voice per engine, this month and last. Then gained and lost citations with the reason for each. Then AI referral traffic and conversions. Then next month's three actions. Write it so a business owner understands it without a glossary.

The report is the whole reply. Nothing comes before the conclusion and nothing comes after the three actions. Answer client questions (such as a request for a guarantee) inside the report, above the actions. Any check the sender must make before sending goes into the actions or into one line of limits above them.

## Rules that matter
- Report what was measured. Unrun questions are "not checked", never carried over from last month.
- AI referral counts are a floor, because many answers send no referrer or no click at all. Say so.
- Never promise a share of voice. Show the trend and what moved it.
