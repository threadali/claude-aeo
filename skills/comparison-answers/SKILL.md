---
name: comparison-answers
description: Build comparison, versus, alternatives and best for pages that AI engines can quote fairly, with a clear verdict per use case, a comparison table of real attributes, honest limits of the client's own product and sources for every competitor claim. Use when asked to write an X vs Y page, an alternatives to a competitor page, a best tools for a use case list, get cited when ChatGPT or Perplexity compares products, or win AI answers for comparison and decision stage questions.
metadata:
  version: 1.0.0
---

# Comparison answers

Comparison questions are where buyers decide, and assistants answer them with lists and tables. A page that gives a fair verdict for each use case, a clean table and sources gets quoted. A page that says the client wins everything gets ignored.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Pick the question type.** Versus (A or B), alternatives (instead of A), or best for (top options for a use case). Each gets its own page.
2. **Choose the attributes buyers decide on.** Price model and starting price, who it suits, setup time, key limits, integrations, support. Take them from sales calls, reviews and the fan-out map, not from the client's feature list.
3. **Gather facts with sources.** Every competitor fact comes from the competitor's own current page or a dated third party source, with the date checked. Facts you cannot confirm are left out or marked "not confirmed".
4. **Write the verdict first.** One or two sentences at the top that say which option fits which buyer. "Choose A if you need X. Choose B if you need Y."
5. **Build the table** in HTML, options as columns and attributes as rows, with the check date under it.
6. **Give each option a section** with a question heading, who it is for, where it is strong and where it falls short, including the client's own product.
7. **Close with an FAQ** covering switching, price and "is A legit" style questions, written with `faq-blocks`.

## Output format
The draft page with verdict, table, sections and FAQ, then a source list with dates for every competitor fact.

## Rules that matter
- Name the client's own limits. Engines and buyers trust a page that admits who should pick something else.
- No false or unconfirmed claims about competitors. That is a trust problem and can be a legal one.
- Recheck competitor facts every quarter and show the check date.
