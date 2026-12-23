---
name: question-research
description: Find the real questions buyers ask AI assistants about a business, sourced inside out from support tickets, sales calls, chat logs, reviews and communities before keyword tools, then sorted by persona and buying stage. Use when asked what questions to answer for AEO, what people ask ChatGPT about a product or service, for prompt research, to build a question bank, a persona by stage question grid, a customer language bank, or topics for AI search content when keyword tools show zero volume.
metadata:
  version: 1.0.1
---

# Question research

The best questions are already in the business. Support tickets, sales calls and chat logs hold the exact words buyers use, and nobody else can see them. Keyword tools come last, as a tiebreaker.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Name three personas** narrowly. Role, company or life situation, the problem, what triggered the search, what success looks like. "Office manager at a 40 person dental group who just lost their payroll person" beats "small business owner".
2. **Mine sources in this order.** Stop a tier when new questions dry up.
   - Inside. Support tickets, chat and chatbot logs, sales call notes, onboarding questions, refund reasons.
   - Owned. Site search terms, form messages, product analytics, CRM lost reasons.
   - Reviews. The business's and its competitors' reviews, especially the complaints.
   - Communities. Forums, Q&A sites and social threads where the personas talk.
   - Search data. People also ask boxes, autocomplete, Search Console queries, keyword tools.
3. **Keep the buyer's words.** Log each question as it was asked. Do not tidy "why does my invoice keep bouncing" into "invoice delivery issues".
4. **Tag each question** with persona and stage. Stages are problem (they notice something), learning (how does this work), options (what kinds of solution exist), comparison (this versus that), and decision (is this one right for me, price, trust).
5. **Add the constraints people really have.** Location, budget, team size, deadline, the tool they already use, who it is not for. Constrained questions are where AI answers are weakest and where a specific page wins.
6. **Build the language bank.** Eight to twelve exact phrases per persona for headings, opening lines and FAQ questions.

## Output format
A grid of personas by stage with at least eight questions per cell, each tagged with its source tier. Then the language bank. Then a short list of questions that appear in two or more sources, which are the strongest.

## Rules that matter
- Do not drop a question because a keyword tool shows zero volume. Most questions people ask assistants never show volume.
- Problem stage questions describe a symptom and never name a product.
- Remove personal data from anything copied out of tickets or calls.
- Hand the grid to `fan-out-map` and `answer-gap-grading`.
