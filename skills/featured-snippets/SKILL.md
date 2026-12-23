---
name: featured-snippets
description: Win or defend a Google featured snippet and People Also Ask answers for a query the page already ranks for, by reading the live result, matching the answer format (short paragraph, numbered steps, list or table), rewriting only the target section and saying when an AI Overview matters more. Use when asked to win a featured snippet, get position zero, the answer box or a People Also Ask spot, why a competitor holds the snippet, whether to answer with a paragraph, a list or a table, or how to write answers for voice search and voice assistants.
metadata:
  version: 1.0.0
---

# Featured snippets

The featured snippet is the oldest answer box, and the habits that win it are the habits that get a passage quoted by AI engines. Google lifts one short passage from a page that already ranks well. So this is format work on one section, never a rewrite of the page.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Check the page can win.** Google takes the snippet from a page that already ranks on the first page for the query, most often near the top. A page that ranks lower needs SEO work first, so say that and stop.
2. **Read the live result.** Search the query and record whether a snippet shows, who holds it, its format, its exact text and length, the People Also Ask questions under it, and whether an AI Overview sits above it. Write down the device, the place and the date. If you cannot see the results page, write "not checked" and ask for a screenshot. Never rebuild a snippet from memory.
3. **Match the format to the question.**

   | The question asks | Format that fits |
   |---|---|
   | What it is, why, who or when | A short paragraph with the answer in its first sentence |
   | How to do it | Numbered steps that each start with a verb |
   | Which kinds, what to include | A bulleted list of short items |
   | One thing against another, prices or sizes | A small table with short cells |

   When a snippet shows now, its format and length are the best guide. Google has already shown what it accepts for that query, so stay close to that length instead of writing to a fixed word count.
4. **Find the gap on the page.** The usual causes are an answer buried under warm up text, the wrong format, an answer spread over several paragraphs, no heading that states the question, and a passage that needs the text above it to make sense.
5. **Rewrite only that section.** A heading that states the question in the searcher's words. The answer block directly under it in the chosen format. Then the longer explanation for readers who want more. The answer block has to make sense read alone. Leave the rest of the page as it is, so the result can be traced to this one change.
6. **Use the People Also Ask questions.** Each one that fits the page gets its own question heading with a direct answer, or goes to `faq-blocks`. Questions that belong to another topic go to `fan-out-map`.
7. **Say what the snippet is worth.** When an AI Overview fills the top of the result, the snippet sits under it or does not show at all. The same answer block still helps the page get cited there, so do the work, report it as answer quality, and do not promise the snippet.
8. **Wait, then read the result.** Check after the page has been recrawled and on more than one day, because results change from day to day. Log the change and its date. If rankings or conversions for the page fall, put the old section back.

A voice assistant reads one answer aloud, so the paragraph format is the one that matters for spoken answers. Keep it short enough to say in one breath.

## Output format
The current state with query, snippet holder, format, snippet text and date, or "not checked". Then our page with its URL, position if known, where the answer sits and the gap. Then the rewrite with the heading, the answer block with its word count next to the live snippet's, the follow up paragraph and where exactly it goes. Then the People Also Ask questions kept and where each one goes. Then the snippet or AI Overview note, and the recheck plan.

## Rules that matter
- Markup does not request a snippet. Google picks visible text.
- Never promise the snippet, a click rate or a date.
- One section and one change at a time.
- Never invent the live result. What you did not see is "not checked".
