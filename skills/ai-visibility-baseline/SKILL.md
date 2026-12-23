---
name: ai-visibility-baseline
description: Measure where a brand stands in AI answers today by running a fixed question set across ChatGPT, Perplexity, Claude, Gemini, Copilot and Google AI Overviews, recording who is cited, who is mentioned, how the brand is described and how strong each answer is. Use when asked to check AI visibility, AI share of voice, whether ChatGPT or Perplexity mentions a brand, which competitors AI recommends, how AI describes a company, which prompts to track, or to set a starting point before AEO or GEO work.
metadata:
  version: 1.0.1
---

# AI visibility baseline

You cannot prove progress without a starting point. The baseline is a fixed set of questions, asked the same way in each engine, with every answer logged.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Build the question set.** 20 to 50 questions in the words a buyer uses with an assistant, spread across the buying stages (problem, options, comparison, decision). Include branded questions ("is <brand> good for <use>") and competitor questions ("alternatives to <competitor>"). Pull them from `question-research` when it has run.
2. **Fix the conditions.** Logged out or a clean profile, no custom instructions, the same location, the exact same wording. Write the conditions down, because personalisation changes answers.
3. **Run each question two or three times per engine.** Answers vary between runs. A result that appears once in three runs counts as unstable.
4. **Log every answer** in the sheet in `references/log-template.md`. Record cited domains, brands mentioned, whether the brand is cited (linked as a source), mentioned (named without a link) or absent, and the exact words used to describe it.
5. **Grade answer strength** for each question. Strong means confident, specific and sourced the same way across engines. Mixed means partial or inconsistent. Weak means hedged, generic, off topic or wrong. Weak answers are the openings.
6. **Score share of voice.** For each engine, the brand's citations and mentions divided by all brand citations and mentions in the set. Report cited and mentioned separately.
7. **Note the description.** Is the brand described correctly, with the right category, audience and strengths? A wrong description goes to `ai-answer-correction`.

## Output format
The log sheet, then a one page summary with share of voice per engine, the top five competitors by citations, the weak answer questions ranked by business value, and every wrong or outdated description quoted.

## Rules that matter
- Never invent an answer you did not see. If you cannot run an engine, give the person the exact prompts and the sheet to fill.
- Keep the question set and conditions fixed so the next run compares like with like.
- Rerun monthly with `citation-tracking`.
