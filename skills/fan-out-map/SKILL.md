---
name: fan-out-map
description: Break one target question into the sub questions an AI engine expands it into (definitions, conditions, comparisons, constraints and steps), decide which belong on one page and which need their own page, and turn the result into headings. Use when asked for query fan-out, a fan-out map, sub queries for AI Mode or AI Overviews, how to cover a topic so AI cites it, what H2s an AEO article needs, or whether one question needs one article or several.
metadata:
  version: 1.0.0
---

# Fan-out map

An AI engine rarely searches the question it was given. It splits it into several narrower searches, pulls the best passage for each and writes one answer. Pages that answer those narrower questions get cited even when they do not rank for the main one. Map the split before you write.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Write the core question** exactly as the persona would ask it, with their constraint. Name the persona and stage.
2. **Expand it in five directions.** Aim for 8 to 15 sub questions in total.
   - Meaning. What is it, what does a term mean.
   - Conditions. When does it apply, when does it not.
   - Comparison. This versus that, alternatives.
   - Constraints. Budget, location, size, time, the tool they already have, who it is not for.
   - Steps. How to do it, in what order, what it costs in time.
3. **Check the expansion against reality.** People also ask boxes, follow up suggestions in the engines, and the questions from `question-research`. Add what they show and you missed.
4. **Note who covers each sub question now.** For each, name the pages that answer it well, or write "no good answer". Gaps are where the page earns its place.
5. **Decide one page or several.** Keep sub questions on one page when they share a persona and stage and the page stays under about 2,500 words. Split a sub question out when it serves another stage, another persona, or needs more than about 1,500 words alone. More pages means more passages that can be cited.
6. **Turn each kept sub question into a heading** in the buyer's words, with the constraint inside it. Order them from meaning to steps.

## Output format
A table with the columns sub question, direction, stage, who answers it now, gap (yes or no), keep or split. Then the page decision with the reason, and for each page the title, the core question and the H2 list.

## Rules that matter
- Cover at least 80 percent of the kept sub questions on the page. Thin coverage loses to a page that covers the set.
- Sub questions from different stages on one page mean the page is trying to be two pages. Split it.
- Do not judge sub questions by search volume. Most have none and still decide citations.
- Hand pages to `answer-first-writing`.
