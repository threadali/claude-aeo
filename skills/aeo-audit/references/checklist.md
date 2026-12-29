# Page answer checklist

Ten checks per page. `page_facts.py` helps with the ones marked "script points", and you still read the text before you decide. The checks are not equal. A buried answer or an unproven claim matters more than a missing summary, so do not add them up.

| No. | Check | Passes | Partly | Fails | How to look |
|---|---|---|---|---|---|
| 1 | Opening answer | The first sentence under the title answers the main question and can be read aloud in one breath, ideally 20 to 40 words | The answer is in the first paragraph, not the first sentence | It starts with a warm up, a history or a sales line | Script points, then read |
| 2 | Summary near the top | A few facts, each complete alone. Not needed on a short page | Present, but the lines are teasers | None | Read |
| 3 | Question headings | Every H2 is something a buyer would type or say | More than half are | Mostly labels such as "Overview" or "Benefits" | Script points |
| 4 | Sections answer first | The first two to four sentences under each H2 answer that H2 | Most do | The answer comes last or never | Script lists first sentences |
| 5 | Sections stand alone | Nothing points outside the section | One or two slips | "As mentioned above", or openings such as "It" and "This" | Script points, then read |
| 6 | Specific claims | A number, threshold, time frame, named source or clear condition in each section | In more than half | General advice throughout | Script counts numbers. A number is not always a claim |
| 7 | Original information | Something the top pages do not have, such as a fact with sample and period or a gap they leave open | A real example with little detail | Nothing new, or the same points in other words | Compare with the top three pages |
| 8 | FAQ | Real questions the body does not answer, each answer short enough to quote whole. No block is fine when no such question is left | Present, but repeats the body | Invented questions, or real ones left unanswered | Read |
| 9 | Author and date | Real name with a page that proves experience, and a visible updated date matching the markup | One of the two | Neither | Script points |
| 10 | Markup | Valid, linked, and equal to the visible text | Valid but thin | Broken, or says something the page does not | `aeo-schema` |

## What the result means

| You see | Next |
|---|---|
| Nothing important fails | Leave the page. Spend effort on reputation and measurement |
| The page is sound and some sections fail | Rewrite those sections with `answer-block-rewrite` |
| The opening, most sections or the proof fail | Rebuild from a fan-out map with `answer-first-writing`, on the same address |

## Two reading tests

1. **Cover test.** Hide everything above one section and read it. If you need the hidden part to understand it, check 5 fails.
2. **Swap test.** Replace the brand name with a competitor's. If the section still reads as true, it holds nothing original and check 7 fails.
