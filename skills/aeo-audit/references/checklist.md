# Page answer checklist

Ten points per page, one per check. Half a point is allowed where the table says so. `page_facts.py` measures the ones marked "script points", and you still read the text before you award the point.

| No. | Check | Full point | Half point | No point | How to look |
|---|---|---|---|---|---|
| 1 | Opening answer | The first sentence under the title answers the main question and can be read aloud in one breath, ideally 20 to 40 words | The answer is in the first paragraph, not the first sentence | It starts with a warm up, a history or a sales line | Script points, then read |
| 2 | Summary near the top | Three to five facts, each complete alone | Present, but the lines are teasers | None | Read |
| 3 | Question headings | Every H2 is something a buyer would type or say | More than half are | Mostly labels such as "Overview" or "Benefits" | Script points |
| 4 | Sections answer first | The first two to four sentences under each H2 answer that H2 | Most do | The answer comes last or never | Script lists first sentences |
| 5 | Sections stand alone | Nothing points outside the section | One or two slips | "As mentioned above", or openings such as "It" and "This" | Script points, then read |
| 6 | Specific claims | A number, threshold, time frame or named source in each section | In more than half | General advice throughout | Script counts numbers. A number is not always a claim |
| 7 | Original information | One fact with sample and period, or a gap answered that top pages leave open | A real example with no figures | Nothing new | Compare with the top three pages |
| 8 | FAQ | Three to eight real questions the body does not answer, each answer short enough to quote whole (ideally four sentences or fewer) | Present, but repeats the body | None, or invented questions | Read |
| 9 | Author and date | Real name with a page that proves experience, and a visible updated date matching the markup | One of the two | Neither | Script points |
| 10 | Markup | Valid, linked, and equal to the visible text | Valid but thin | Broken, or says something the page does not | `aeo-schema` |

Check 8 is "not applicable" on pages where an FAQ makes no sense, such as a policy page. Score those out of nine and scale to ten.

## Reading the score

| Score | Meaning | Next |
|---|---|---|
| 9 to 10 | Ready | Leave it. Spend effort on reputation and measurement |
| 6 to 8.5 | Sound page, weak sections | Rewrite the failing sections with `answer-block-rewrite` |
| 0 to 5.5 | The page is built the wrong way round | Rebuild from a fan-out map with `answer-first-writing` |

## Two reading tests

1. **Cover test.** Hide everything above one section and read it. If you need the hidden part to understand it, check 5 fails.
2. **Swap test.** Replace the brand name with a competitor's. If the section still reads as true, it holds nothing original and check 7 fails.
