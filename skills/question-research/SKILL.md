---
name: question-research
description: Find the real questions buyers ask AI assistants about a business, sourced inside out from support tickets, sales calls, chat logs, reviews and communities before keyword tools, then sorted by persona and buying stage. Use when asked what questions to answer for AEO, what people ask ChatGPT about a product or service, for prompt research, to build a question bank, a persona by stage question grid, a customer language bank, or topics for AI search content when keyword tools show zero volume.
metadata:
  version: 2.0.0
---

# Question research

The best questions are already in the business. Support tickets, sales calls and chat logs hold the exact words buyers use, and nobody else can see them. Keyword tools come last, as a tiebreaker.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Read exports the person gives you, public reviews and public threads.
- Draft personas, tags and the grid.

**Ask first**
- Access to tickets, calls or chat logs. Ask for an export with names removed, never a login.
- Quoting a customer's words anywhere public.
- Posting in a community to collect questions.

**Never**
- Leave a name, email, phone, address or order number in the bank.
- Present a question you wrote as one a customer asked. Tag it "draft".
- Drop a question because a keyword tool shows zero volume. Zero volume questions stay. Long, specific questions seldom show volume, and no tool reports what people type into assistants.
- Tidy the wording. "Why does my invoice keep bouncing" stays as it is.
- Copy long passages out of forums. Take the question, note where it was.

## Know the case first

| Case | Richest source | Watch for |
|---|---|---|
| Local service | Phone and message notes, review complaints | Place, urgency and price in one breath |
| SaaS | Tickets, lost deal notes, onboarding calls | Existing users' how to questions are support, not buying |
| Shop | Product questions, returns, marketplace Q&A | Fit, size and compatibility decide the sale |
| Services to businesses | Sales calls, proposals, procurement questions | Several buyers, each with their own questions |
| New business, no history | Competitor reviews, communities, five short interviews | Everything is weaker. Label it |
| Regulated field | Intake forms, helpline themes | Personal data risk is high. Work from themes, not transcripts |

## Inputs and where facts come from

| Tier | Source | What it adds | When missing |
|---|---|---|---|
| Inside | Support tickets, chat and chatbot logs, sales notes, onboarding questions, refund reasons | Exact words, and questions competitors cannot see | "skipped: no inside export", and ask the person for ten questions they answer every week |
| Owned | Site search terms, form messages, lost deal reasons, internal chatbot misses | What visitors looked for and did not find | "skipped: no site search or forms" |
| Reviews | The business's and its competitors' reviews, mostly the middle ratings | Doubts, trade offs, language | "skipped: no reviews found" |
| Communities | Forums, Q&A sites, social threads, video comments | Honest comparisons and constraints | "skipped: no active community found" |
| Search | People also ask, autocomplete, Search Console queries, keyword tools | Breadth and wording variants | "skipped: no search data" |

`references/mining.md` lists what export to ask for, the search terms and filters for each source, and what to remove first. With little or no data, start with `references/no-data.md`.

Work down the list and leave a tier when about ten items in a row bring nothing new. When tiers disagree about what buyers care about, trust the higher one and note the difference.

## Step 1. Name three personas

Write each one narrowly enough that you could pick the person out of a room.

| Field | Good | Too vague |
|---|---|---|
| Role and setting | Office manager at a 40 person dental group | Small business owner |
| Trigger | The person who ran payroll left last week | Wants better payroll |
| Has today | A spreadsheet and an accountant | Nothing |
| Worry | A late payday | Cost |
| Success | Paid on time next month without learning tax rules | Efficiency |
| Not this person | A firm with its own payroll team | (blank) |

- Take them from real customers. Ask who the last five good customers were and what started the search.
- Three is a working number. Merge two that would accept the same answers.
- Separate the user, the payer and the approver when they are different people.

## Step 2. Mine each tier

**Tickets and chats**
- Search for sentences with a question mark, and for "how do I", "can I", "is it", "why", "does it", "before I buy".
- Read whole tickets for the first fifty. The real question often sits in the second message.
- Split pre sale from post sale. Both matter, and they go to different pages.
- Note how often a theme returns, as "seen 7 times in 200 tickets", never as a percentage of customers.

**Sales calls and lost deals**
- What was asked in the first five minutes.
- What was asked right before "let me think about it".
- Which competitor was named, and in what words.

**Reviews**
- Read three and four star reviews first. They hold trade offs. Five star ones praise and one star ones vent.
- Turn each complaint into the question asked before buying. "Took ages to set up" becomes "how long does it take to set up".
- Do the same for two competitors.

**Communities**
- Search the problem in the buyer's words, not the category name.
- Read the replies. The follow up question is usually sharper than the post.
- Note the date. Old threads describe old products.

**Search**
- Search each root question and copy People also ask, autocomplete and related searches.
- In Search Console, filter queries that begin with a question word, and queries longer than about seven words. Long natural ones may resemble what people ask assistants.
- Ask an assistant what it would need to know before it could recommend something in this category. Its clarifying questions are the constraints buyers will be asked for.

## Step 3. Log each question

```
python "${CLAUDE_SKILL_DIR}/scripts/question_bank.py" --template > questions.csv
```

| Column | Rule |
|---|---|
| question | As asked. Remove personal details only |
| persona, stage | One each. If two fit, choose the one closer to buying |
| constraint | The condition that changes the answer, or empty |
| source_tier | One or more of inside, owned, reviews, communities, search, draft, separated by semicolons |
| source | Where, in general terms, such as "ticket export March" |
| times_seen | A count, or empty |

Check each row with lines R1 to R12 in `references/mining.md`. The usual faults are tidied wording (R1), two questions in one row (R2) and a constraint nobody gave (R9).

**Stages**

| Stage | The person | Sounds like | Rule |
|---|---|---|---|
| Problem | Notices something is wrong | "Why does my…" | Describes a symptom. Never names a product |
| Learning | Wants to understand | "How does … work" | No brand |
| Options | Wants to know what exists | "What can I do about…" | Kinds of solution, not brands |
| Comparison | Has a shortlist | "X or Y for…" | Names or types side by side |
| Decision | Nearly ready | "Is X right for…", "what does X cost" | Price, trust, fit, terms |

## Step 4. Add the constraints people really have

Take the strongest ten questions and ask what would change the answer.

- Place, budget, size of team or home, deadline.
- The tool, system or product they already own.
- Rules they must follow.
- Skill, health, age or access needs.
- Who it is not for.

Write the constrained version beside the plain one, for example "for a clinic with two therapists". Our working view is that AI answers are often weakest on constrained questions, so a specific page has more room there. `answer-gap-grading` tests that per question. Keep only constraints a source shows or the owner confirms.

## Step 5. Build the language bank

Eight to twelve exact phrases per persona.

| Phrase as said | Means | Trade word to avoid | Use in |
|---|---|---|---|

- Keep odd and informal wording. It is what people type.
- Note words the business uses that no customer does.
- Mark phrases that need permission before being quoted as somebody's words.

## Step 6. Clean and check

```
python "${CLAUDE_SKILL_DIR}/scripts/question_bank.py" questions.csv --products "<Product>;<Competitor>"
```

- Read each close pair. Same answer means merge, keep the more natural wording and add up the counts. Different answer means keep both.
- Read every row flagged for personal data, and then a random ten that were not.
- Rewrite problem questions that hold a product name, or move them to a later stage.
- Run lines B1 to B7 of `references/mining.md` on the bank as a whole.
- Fill thin cells by going back to a source. If nothing turns up, write "thin, no source" and do not invent eight questions to fill it.

**Score the bank**

| Category | Points | Full marks |
|---|---|---|
| Real sources | 30 | 80 percent or more of rows from a real source, inside tier included |
| Coverage | 20 | Eight or more per persona and stage, or the thin cells explained |
| Constraints | 15 | About a third of rows carry one |
| Wording | 15 | Reads like people, not keywords |
| Clean | 10 | No personal data, no duplicates |
| Confirmed twice | 10 | Ten or more questions found in two tiers |

Pass is 75 as a starting value you can change. With no inside source, 70 is the ceiling, and the bank is called "outside view only".

## Look where a careless pass does not

- Questions the chatbot failed to answer.
- Site searches with zero results.
- Out of hours messages. People ask blunter things at night.
- Emails that open with "stupid question, but".
- Questions sent to a partner or reseller and not to the business.
- What people ask before cancelling.
- Questions in the other languages customers use.
- Silence. An expected question nobody asks may already be answered well, or the wrong people are arriving.

## Ask only when it changes the work

- "Can you export 200 recent tickets with names removed?" Recommend yes, the last three months. Without it, ask for ten questions from memory.
- "Which customers would you like more of?" Recommend the most profitable group. It decides the personas.
- "Which competitors come up in sales?" Assume the two that reviews mention most.

## Done when

- Three personas each have every field filled from a source or marked assumed.
- Each row has a persona, a stage and a tier.
- The script was run, and every flag was read and settled.
- Ten rows were traced back to their source, with the result noted.
- Questions confirmed in two tiers are listed.
- Skipped tiers are named with the reason.

## Write up

**What stands out (three bullets).** The loudest worry, the biggest surprise, the thinnest area.

**Grid (table).** Counts per persona and stage, from the script.

**Questions (table, also `questions.csv`)**

| Id | Question as asked | Persona | Stage | Constraint | Tier | Times seen |
|---|---|---|---|---|---|---|

**Strongest questions (table).** Found in two or more tiers.

**Language bank (table).**

**Next actions (table)**

| No. | Action | Effort | Expected effect | Skill |
|---|---|---|---|---|

**Still open (bullets).** Skipped tiers and what would fill them.

## Illustration

*Cadence Home, an invented exercise bike brand. The questions are drafts written to show the tags, and no customer data was used.*

| Question | Persona | Stage | Constraint | Tier |
|---|---|---|---|---|
| Why do I quit every workout plan after two weeks? | New parent at home | problem | time | draft |
| Is a spin bike loud in a flat? | Renter with neighbours below | options | flat | draft |
| Exercise bike or gym for someone who travels half the month? | Consultant | comparison | travel | draft |
| Do I still pay every month if I stop using it? | New parent at home | decision | commitment | draft |

- The first row names no product, so it belongs to the problem stage.
- "Is it a good bike" was left out. No constraint, and no person behind it.
- Every row is "draft", so this bank scores low until reviews or tickets confirm it.

## Hand-offs

- `answer-gap-grading` takes `questions.csv` and ranks it.
- `ai-visibility-baseline` takes 20 to 50 questions across the stages.
- `fan-out-map` takes one chosen question with its persona.
- `faq-blocks` takes short decision stage questions, and the language bank goes to whoever writes.
