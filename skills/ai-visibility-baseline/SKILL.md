---
name: ai-visibility-baseline
description: Measure where a brand stands in AI answers today by running a fixed question set across ChatGPT, Perplexity, Claude, Gemini, Copilot and Google AI Overviews, recording who is cited, who is mentioned, how the brand is described and how strong each answer is. Use when asked to check AI visibility, AI share of voice, whether ChatGPT or Perplexity mentions a brand, which competitors AI recommends, how AI describes a company, which prompts to track, or to set a starting point before AEO or GEO work.
metadata:
  version: 2.0.0
---

# AI visibility baseline

You cannot prove progress without a starting point. The baseline is a fixed set of questions, asked the same way in each engine, with every answer logged. Its value is that it can be repeated, so the conditions matter as much as the answers.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Draft the question set, the conditions sheet and the log.
- Run questions in any engine you can really reach, inside its terms.
- Summarise a log the person filled in.

**Ask first**
- Paid tools or API calls. Name the cost and get a yes with a limit.
- Using the person's own signed in accounts. Their history can bend the answers.

**Never**
- Write down an answer you did not see. If you cannot run an engine, hand over the prompts and the sheet.
- Tell the engine who you are before asking. "We are Acme, do you recommend Acme" measures nothing.
- Reword a question half way because the answer was poor.
- Report one run as what the engine says.
- Treat an API answer as the same thing as the app. They can use different models, search settings and instructions.

## Know the case first

| Case | Question set leans toward | Watch for |
|---|---|---|
| Local or service area business | "near me", named places, price, emergency, "who is best for" | Location of the device. Map packs and directories take most citations |
| SaaS or software | Alternatives, integrations, team size, migration, price | Old review pages, renamed products |
| Shop or brand | Best for a use, compatible with, worth it, returns | Retailers cited in place of the brand |
| Services to other businesses | How to choose, cost ranges, risk, who does this in a sector | Few brand names at all, so mentions are scarce and valuable |
| Unknown or new brand | Fewer branded questions, more category ones | An engine guessing about the brand. Log it as wrong, not as visibility |
| Name shared with another thing | Add the category to every branded question | Mix ups. Send them to `ai-answer-correction` |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Brand, domain, category, places served | Yes | What to look for | Read the site |
| Three to five competitors | Yes | Comparison | Draft from the first runs, since engines name them |
| Question bank | Helps | Real wording | Draft 20 to 50 and mark them a draft |
| Access to the engines | Helps | Answers | Hand over prompts. Every engine not run reads "not checked" |
| The correct facts (price, places, products) | Yes | Judging whether a description is right | Ask the owner. Do not judge from the site alone when it contradicts itself |

## Step 1. Build the question set

Aim for 20 to 50. Fewer than 20 swings too much from run to run. More than 50 is rarely rerun by hand.

| Group | Share of the set | Example shape | Tells you |
|---|---|---|---|
| Problem | about 20 percent | "Why does my [symptom]" | Whether you are met early |
| Options | about 25 percent | "What are the ways to [result] for [situation]" | Whether your category is offered |
| Comparison | about 20 percent | "[A] or [B] for [use]", "alternatives to [competitor]" | Who you are set against |
| Decision | about 20 percent | "Best [category] for [constraint]", "how much does [service] cost in [place]" | Who gets recommended |
| Branded | about 15 percent | "Is [brand] good for [use]", "what does [brand] cost" | Whether the facts are right |

**Checks on each question**
- Worded as a person talks to an assistant, usually with a constraint.
- One question, not two.
- Unbranded questions hold no hint of the brand, its slogan or a feature name only it uses.
- Someone who gets a good answer could become a customer.
- Still valid in a year. Leave out dated events, or the comparison breaks.
- Has a fixed id that never changes, such as Q01.

Shapes for each group, sorted by kind of business, are in `references/question-sets.md`, with twelve tests (Q1 to Q12) for the finished set. Run all twelve before you ask for approval.

**How to spread the set over several offers**

| The business has | Do |
|---|---|
| One main offer | All five groups on that offer |
| Two or three offers | At least five questions each, decision stage first |
| Many offers | Choose the three that earn most. Say which are not measured |
| Several places | The same three decision questions in each place, and the rest once |
| Several languages | A set of its own for each, written by someone who speaks it. A translated question is often one nobody asks |

Report branded and unbranded results apart. Mixing them makes any brand look visible.

Get the set approved, then freeze it. Later additions get new ids and start their own history.

## Step 2. Fix the conditions

Write this once and reuse it every month.

| Condition | Set it to |
|---|---|
| Account | Logged out where the engine allows, or a clean account used for nothing else |
| Memory and custom instructions | Off |
| Web search | On, or automatic, and write down which. Off measures the model's memory instead |
| Mode or model | The default a normal person gets. Note the name shown |
| Place | Same city and network each time. Write it down |
| Language and device | Fixed |
| Chat | A new chat for every question, or the last answer leaks into the next |
| Runs | Two or three per question and engine, ideally on different days |
| Time window | All runs inside about a week |

**Engine notes**

| Engine | Note |
|---|---|
| ChatGPT | May search on its own or when search is picked. Log whether sources were shown |
| Perplexity | Its help page describes numbered citations. Log the numbered ones used in the text, not the whole list |
| Google AI Overviews | Does not show for every query. "No overview" is a valid result, not a blank |
| Google AI Mode | A separate surface from AI Overviews. Log it as its own engine |
| Gemini, Copilot | Sources can sit behind a button. Open it before writing "no sources" |
| Claude | Decides for itself when to search, and cites when it does. Ask it to search the web if the test needs sources |

Before the first question, run lines C1 to C9 in `references/run-checks.md`. Most ruined baselines are ruined there, by a signed in account or a location nobody looked at.

**Work out the size first.** Questions times engines times runs is the number of answers to read. 25 questions in three engines, twice, is 150 answers. If that is more than the person will do, cut engines before questions.

## Step 3. Run and log

Log at the time, one row per question, engine and run. The full column guide is in `references/log-template.md`.

```
python "${CLAUDE_SKILL_DIR}/scripts/visibility_log.py" --template > log.csv
```

For every answer, record these.
- **Cited.** The brand's own site is linked as a source. Yes or no.
- **Named.** The brand is written in the answer. Yes or no. It can be named without being cited, and cited without being named.
- **Primary.** It is the first recommendation or the main source. Yes or no.
- **Cited domains.** Every source used, bare domain, in order.
- **Brands named.** Every competitor, in order.
- **Described as.** The exact words about the brand, copied and not summarised.
- **Proof.** A screenshot or shared link for anything you will quote to a client.

Lines C10 to C29 in `references/run-checks.md` cover what goes wrong while running and logging, such as a usage limit, an answer that asks a question back, or the brand shown only in a shopping card.

**Cases that make people log the same answer in two ways**

| The answer | Cited | Named | Primary |
|---|---|---|---|
| Links to your blog, never writes your name | yes | no | yes, if it is the main source |
| Writes your name, links to a review site | no | yes | yes, if it is the first recommendation |
| Lists you fourth of six | as shown | yes | no |
| "Avoid [brand] if you need" | as shown | yes | no, and copy the sentence |
| Links to your app store or marketplace page | no, note it | as shown | as shown |
| Names a product of yours, not the company | as shown | yes, if your list of variants holds it | as shown |
| Uses your name for another company | no | no | no, and send it to corrections |

## Step 4. Grade each answer

| Grade | Condition |
|---|---|
| Strong | Specific, sourced, answers the question asked, and agrees across runs |
| Mixed | Partly answers, or one sign of weakness, or runs disagree |
| Weak | Two or more signs of weakness, or no useful answer |

**Signs of weakness.** Hedging with nothing after it. Praise with no names or numbers. An answer to a broader or different question. Sources that do not say what they are cited for. Old prices or closed companies. A different answer on the next run.

**Examples of the three grades,** for "how long does a boiler service take".

- Strong. Gives a time range, says what makes it longer, cites a page that says so, and says the same on the next run.
- Mixed. Gives a range with no source, or the right range for a different kind of boiler.
- Weak. "It depends on many factors, so contact a professional."

Open at least one cited source for each decision question and check it says what the answer claims. This is where wrong facts surface.

## Step 5. Count

```
python "${CLAUDE_SKILL_DIR}/scripts/visibility_log.py" log.csv --domain <domain> --brand "<Brand>"
```

| Number | How it is counted | Read it as |
|---|---|---|
| Cited share | Questions where the site is cited in more than half the runs, divided by questions run | How often you are a source |
| Named share | The same for the brand name | How often you are recommended or discussed |
| Primary | Questions where you lead the answer | Quality of the visibility |
| Unstable | Questions that differ between runs | How much to trust the rest |
| Share of citations | Your citations out of all sources cited | Share of voice as a source |
| Share of mentions | Your mentions out of all brand mentions logged | Share of voice as a recommendation |

- Keep engines apart. An average across engines hides the one that needs work.
- Keep cited and named apart. They have different fixes.
- Below about 20 questions or with single runs, give counts ("4 of 18") and no percentages.
- Never compare your share with a figure from a vendor report. The question sets differ.

**A check by hand.** Pick one question and engine, and count its rows yourself. If your result differs from the script, the log has a spelling variant or a blank that means two things. Lines C24, C25 and C29 say how to clean it.

## Step 6. Read what it means

Run lines C30 to C40 in `references/run-checks.md` on the summary before anyone sees it. Then find the pattern.

| Pattern | Likely reason | Next |
|---|---|---|
| Named, not cited | Others vouch for you, your pages are not quotable | `answer-block-rewrite` |
| Cited, not named | Your page informs the answer and the reader never learns who you are | State the brand's part in the fact, `information-gain` |
| Neither, in every engine | Access, or an unknown brand | `ai-crawler-access`, then `entity-building` |
| Present in one engine only | Supply of pages for the others | `ai-engine-playbook` |
| Fine when branded, absent otherwise | Known, not recommended | `brand-mentions` |
| Same few domains cited everywhere | Those pages decide the category | Get listed there, `brand-mentions` |
| Described wrongly | Old or conflicting sources | `ai-answer-correction` |
| Only weak answers in a group | Open ground | `answer-gap-grading` |

**Which opening to take first**

| Condition | Order |
|---|---|
| Decision question, weak answers, and you have the fact it lacks | First |
| You are cited, and described wrongly | First, as a correction |
| Decision question, a strong answer, a rival named | Second. Read what the source has and you have not |
| Options question, weak answers everywhere | Second |
| Problem question with strong answers from large reference sites | Last, or never |

A table that sorts a wrong or odd answer by its likely cause is in `references/run-checks.md`.

## Look where a careless pass does not

- Sources folded behind "more" or an icon.
- The brand inside a table or a list item, and not in the prose.
- A misspelled or former brand name. Search the answer for each variant.
- A reseller, directory or app store page that is yours in practice and not your domain.
- The follow up questions the engine suggests. Save them for the next map.
- Answers that recommend you for the wrong audience. That looks like a win in the count and sends the wrong people.
- Warnings about the brand, such as "some users report". Trace the source.

## Score the baseline itself

This grades the quality of the measurement, not the brand.

| Category | Points |
|---|---|
| 20 or more questions across all five groups | 25 |
| Three or more engines, each run for real | 20 |
| Two or more runs per question and engine | 20 |
| Conditions written down and repeatable | 15 |
| Exact descriptions and sources logged | 20 |

Pass is 80 as a starting value you can change. Under that, call it a snapshot and not a baseline, and say what is missing.

## Ask only when it changes the work

- "Which three competitors do you lose work to?" Recommend the ones sales meets, not the largest in the market. If there is no answer, use those the engines name most.
- "Which place should we test from?" Recommend the main market. Assume the head office city.
- "May we spend on a tool or API?" Recommend no for the first baseline.

## Done when

- The frozen question set, conditions sheet and log exist as three saved files.
- Each question has two or more runs in each engine that was used.
- Every engine not run is listed as "not checked", with the prompts ready to paste.
- Every description of the brand was compared with the owner's facts and marked right, outdated or wrong.
- Five random log rows were checked against their screenshots.
- Lines Q1 to Q12 and C1 to C40 have a mark, and every fault was fixed or is named under the limits.
- The date of the next run is set.

## Write up

**Verdict (two lines).** Where the brand stands and the most useful opening.

**Summary per engine (table from the script).**

**Competitors (table)**

| Brand | Named in | Cited in | Engines | Usually described as |
|---|---|---|---|---|

**Most cited domains (table)**

| Domain | Type | Times cited | Are we on it |
|---|---|---|---|

**Openings (table)**

| Id | Question | Stage | Engine | Grade | Why weak | What we could add |
|---|---|---|---|---|---|---|

**Descriptions to correct (bullets).** Exact quote, engine, date, the right fact.

**Actions (table)**

| No. | Action | Effort | Expected effect | Skill |
|---|---|---|---|---|

**Limits and still open (bullets).** Conditions, engines not run, how many answers were unstable.

## Illustration

*Palabra Daily, an invented language app, with a made up result. No engine was run.*

| Id | Question | Group | Engine | Runs | Named | Cited | Described as |
|---|---|---|---|---|---|---|---|
| Q07 | What is a good way to learn Spanish in ten minutes a day? | Options | (example) | 3 of 3 | 3 | 0 | "a free app with short daily lessons" (illustrative) |

- **Reading.** Named every time and never cited. The likely reading is that the brand is known and its site gave nothing worth quoting. Open the sources to see who was quoted instead.
- **What that means for work.** More mentions would add little here. A page that answers how far ten minutes a day gets a learner, with the company's own data, would give an engine something to cite. The next run shows whether it does.
- **What would be wrong.** Reporting "100 percent visible in AI" from one question.

## Hand-offs

- `answer-gap-grading` takes the log and ranks the questions.
- `citation-tracking` reruns the same files next month.
- `ai-answer-correction` takes each wrong description.
- `brand-mentions` takes the list of most cited domains.

## Field notes

- Answers can change in the middle of a week when a model or search partner changes. Note the model name shown, so a jump next month can be explained.
- Asking the engine which sources it used after the fact can produce sources it never opened. Trust the links shown with the answer.
- Paste questions from the sheet. Retyping adds small changes that shift results.
- A comma inside a brand name breaks lists in a cell. Write it without the comma in the log.
