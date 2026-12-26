# Answer log template

One row per question, per engine, per run. Save as CSV so `visibility_log.py` can read it.

| Column | Fill it with | Common mistake |
|---|---|---|
| date | Day of the run, such as 2026-12-01 | One date for a run that took a week |
| question_id | Q01, Q02 and so on, never reused | Renumbering after sorting |
| question | Exact wording pasted into the engine | Tidied wording |
| stage | problem, options, comparison, decision or branded | Leaving branded questions mixed in |
| engine | ChatGPT, Perplexity, Claude, Gemini, Copilot, AI Overviews, AI Mode | "Google" for three different surfaces |
| run | 1, 2 or 3 | Overwriting run 1 |
| answer_strength | strong, mixed or weak | Grading the brand's result and not the answer |
| cited_domains | Bare domains, separated by semicolons, in the order shown | Full links, or every search result |
| brands_mentioned | Names separated by semicolons, ours included | Only competitors |
| us_cited | yes or no | "maybe" |
| us_mentioned | yes or no | Counting a mention inside a source title |
| us_primary | yes or no | Yes because we were in the list |
| described_as | Exact words | A summary |
| notes | No sources shown, no overview, odd behaviour, link to the screenshot | Empty when the answer was unusual |

## Example rows (illustrative)

| date | question_id | question | stage | engine | run | answer_strength | cited_domains | brands_mentioned | us_cited | us_mentioned | us_primary | described_as | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-01 | Q12 | best payroll tool for a 20 person agency | decision | Perplexity | 1 | mixed | a.example; b.example | A; B; Us | no | yes | no | "a simple payroll app for freelancers" | wrong audience |
| 2026-12-03 | Q12 | best payroll tool for a 20 person agency | decision | Perplexity | 2 | mixed | a.example; c.example | A; C | no | no | no | | differs from run 1 |

## Conditions sheet

```
Run window            <first day> to <last day>
Place and network     <city, home or office>
Account state         <logged out, or clean account>
Memory, instructions  off
Web search            <on, automatic or off, per engine>
Model or mode shown   <per engine>
Language and device   <language, desktop or phone>
Runs per question     <n>
Run by                <name>
```

## Prompts to hand over when you cannot run the engines

Give the person this block with the questions filled in.

```
1. Open a new private window. Go to <engine>. Do not sign in if it lets you skip.
2. Start a new chat. Paste the question exactly.
3. When the answer finishes, open the sources list.
4. Fill one row of the sheet. Copy the words about us exactly.
5. Take a screenshot and name it <question id>-<engine>-<run>.
6. Start a new chat for the next question.
7. On another day, do the same set again as run 2.
```

## A follow up worth asking

After logging the answer, never before, ask this in the same chat.

"What angle did each of these sources cover, and what is missing from all of them?"

Treat the reply as an idea for the next page and check it by reading the sources. It is not evidence about how the engine chooses.
