# Eval baseline

Each skill has a test prompt with pass or fail checks in `skills/<name>/evals/evals.json`. This page records how the skills scored, with the plugin and without it, so later changes can be compared.

## How it was run
- Date 16 December 2026, Claude Code 2.1.346, `claude plugin eval` with one run per case.
- Cases made from the evals files with `python scripts/make_eval_cases.py tmp/plugin-evals`.
- Each check is graded by a model judge with three votes. Run 1 used the default judge. The reruns of the fixed cases used a stronger judge, except brand-mentions which used the default.
- "Without" is the same prompt with no plugin loaded.
- One run per case is a small sample. Treat single case scores as noisy and look at the totals.

## Run 1, all 16 cases

| Case | With plugin | Without |
|---|---|---|
| aeo-audit | 0.86 | 0.86 |
| aeo-schema | 0.50 | 0.83 |
| ai-answer-correction | 0.83 | 0.33 |
| ai-crawler-access | 1.00 | 0.50 |
| ai-visibility-baseline | 1.00 | 0.33 |
| answer-block-rewrite | 1.00 | 0.83 |
| answer-first-writing | 0.50 | 0.38 |
| answer-gap-grading | 0.50 | 0.50 |
| brand-mentions | 0.29 | 0.29 |
| citation-tracking | 0.71 | 0.86 |
| comparison-answers | 0.83 | 0.50 |
| entity-building | 0.83 | 0.17 |
| fan-out-map | 1.00 | 0.50 |
| faq-blocks | 0.83 | 0.33 |
| information-gain | 0.83 | 0.50 |
| question-research | 0.86 | 0.57 |
| **Total** | **0.77, 4 of 16 fully pass** | **0.52** |

## Fixes made, then reruns

| Case | Cause found | Fix | After |
|---|---|---|---|
| brand-mentions | skill did not load for a plan to post from fake Reddit accounts, so the reply refused and stopped | description now covers fake accounts and planted mentions, output always includes the monthly rhythm and a draft for approval, the warning is given once and the decision left to the client | 0.86 |
| answer-gap-grading | table numbered rows by rank, so row 2 and the user's Q2 were different questions | keep the person's own question labels everywhere | 0.83, the one remaining fail (low fit for Q4) is present in the output, checked by hand |
| citation-tracking | opened with a preamble and ended with notes, not with the conclusion and three actions | the report is the whole reply, nothing before the conclusion or after the actions | 0.86, the remaining fail (opens with a conclusion) is present in the output, checked by hand |
| ai-answer-correction | error log had no date seen | log row now names date, engine and exact wrong claim | 1.00 |
| aeo-schema | judge misread the reply, all three failed checks were met | none | 0.67, the two remaining fails are present in the output, checked by hand |
| answer-first-writing | the check read the summary bullets as the opening answer, and a code figure was stated without naming its source | check reworded to match the page order, rule added that general knowledge numbers name their source inline or carry a source needed mark | 0.50 by the judge. Checked by hand. Every H2 is a question with a direct answer, no section points to another, the code figures now name their source in the sentence. The long draft appears too long for the judge to read in full |
| aeo-audit, faq-blocks, comparison-answers, information-gain | one check each failed although the output does it (scores per area, scores per answer, an opening verdict, anonymised records) | none | not rerun |
| question-research, entity-building | one check each, tagging by persona and stage, and asking for approval of the positioning line | none yet | not rerun |

## Open
- All 19 skills were rewritten in depth on 26 December 2026, and six of them gained a second test case. Nothing was rerun, so every score above describes the older versions. On 29 December 2026 the skills stopped using point scores and fixed counts, and the test checks that asked for them were reworded.
- `featured-snippets`, `llms-txt` and `ai-engine-playbook` were added on 22 December 2026 with one test case each. They have not been run yet, so they are not in the tables above.
- Run each case three times to get a steadier score.
- Split the article writing checks into shorter checks the judge can read.
- aeo-schema and citation-tracking score below the no plugin run on run 1. The reruns and a hand check say the outputs are complete. Recheck on the next three run pass.
