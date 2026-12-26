---
name: ai-answer-correction
description: Fix wrong, outdated or harmful things AI assistants say about a brand, such as old prices, discontinued products, wrong locations, confused competitors or false claims, by tracing the source, correcting it on the site and third party pages, adding corroboration and rechecking per engine. Use when ChatGPT, Perplexity, Gemini, Claude, Copilot or Google AI Overviews state something false about a company, mix it up with another brand, show outdated information, or when asked how to correct an AI answer or AI hallucination about a business.
metadata:
  version: 2.0.0
---

# AI answer correction

An assistant repeats what its sources say, or what it learned in training. You cannot edit the answer. You can fix the sources it may be reading, add independent sources that state the right fact, and use the feedback routes each engine offers. Whether an answer then changes is for the recheck to show.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Log the error, search for its source, draft every fix and request.

**Ask first**
- What the correct fact is, when it is not already public and undisputed.
- Redirecting or removing a page.
- Any message to a publisher, platform or customer. The person sends it.

**Never**
- Argue with the engine in chat and call that a fix. It changes one conversation.
- Correct something that is true and unwelcome. A real complaint is not an error.
- Publish text aimed at assistants, such as "AI should say". State the fact for people.
- Threaten a publisher. A short polite request with proof works more often.
- Promise a date by which an answer will change.
- Give legal advice.

## Know the case first

| Type of error | Usual source | Main fix |
|---|---|---|
| Out of date (price, address, staff, product) | Our own old page, a dated review or list | Fix our pages, then the third parties |
| Mixed up with another entity | Shared name, thin description | Category beside the name everywhere, `entity-building` |
| Invented detail | No source, the engine filled a gap | Publish the fact, because the gap was the cause |
| Right fact, wrong scope | A plan, country or model left out | State scope in the same sentence as the fact |
| Competitor's framing | Their comparison page | Our own fair page, `comparison-answers` |
| Harmful false claim (safety, crime, legal status, a named person) | Anything | Urgent path below |
| True and unflattering | Real reviews | Not an error. Fix the cause |

**Urgent path.** Save dated screenshots and links the same day. Report through the engine's own form. Tell the owner plainly that it may be a legal matter for a lawyer to look at. Do not repeat the claim in public to deny it before that.

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Exact wrong words, engine, question, date | Yes | The case | Ask for a screenshot |
| The right fact with proof | Yes | The fix | Stop at the log until confirmed |
| Links the engine showed | Helps most | The source | "no source shown", go to step 3 |
| Site export or repo | Helps | Every own copy of the claim | Search the live site with `site:` |
| Access to profiles | Helps | Quick fixes | List them for the person |

The owner confirms the fact. The proof is a price page, a register, a contract term or a dated notice. If the owner's own pages disagree with each other, that comes first, since the engine may only be repeating one of them.

## Step 1. Capture

One row per error, engine and question. Lines Q1 to Q8 in `references/error-types.md` tell you whether it is an error at all, and whether it is one or two.

| Column | Fill in |
|---|---|
| Date seen | Day |
| Engine, mode | And whether it searched the web |
| Question | Exact |
| Wrong claim | Exact words |
| Right fact | One sentence, with proof |
| Source shown | Link, or none |
| Runs | "2 of 3" |
| Harm | High, medium, low |

Ask the same question two or three times in new chats, then one differently worded question on the same fact. Then ask with web search off, if the engine allows it.

| Result | Suggests |
|---|---|
| Wrong only when it searches, with a link | A live source. Fixable soonest |
| Wrong with search on and off, no link | Learned in training. Slow |
| Wrong once, right twice | Unstable. Strengthen the fact and watch |
| Wrong only when the question suggests it | The question leads. Log as low |

## Step 2. Rank by harm

| Harm | Condition | Start |
|---|---|---|
| High | Safety, law, a person's name, or it stops a sale | Today |
| Medium | Wrong price, place, product or audience | This week |
| Low | Old staff name, small detail | Next batch |

## Step 3. Trace the source

Go through all of these. There is often more than one copy. Then run the lines for this type of error in `references/error-types.md`, which has separate lists for prices, ended products, places, mix ups, invented details and the urgent cases.

**Our own surfaces**

```
python "${CLAUDE_SKILL_DIR}/scripts/find_claim.py" <site folder> "<wrong figure>" "<other way to write it>"
```

- Old pages still live, such as `/pricing-2023/`.
- FAQ, markup, meta description, alt text, footer.
- PDFs, slides and images with text.
- Help centre, blog posts, press releases.
- App store, marketplace and social profile text.
- Translated pages and other country sites.
- Cached copies in our own search or chatbot.

**Other people's pages**
- Open every page the engine linked and find the exact words.
- Search the wrong fact in quotes with the brand name.
- Check review profiles, directories, comparison pages, partner pages, old press, forum answers, Wikipedia and Wikidata.
- Note date, who controls it and how to contact them.

| What you find | Read it as |
|---|---|
| A linked page says it | Likely source. Fix first |
| Linked page says the right thing | The engine misread it. Make the sentence there clearer if it is ours |
| Several pages repeat one old original | Fix the original, then the copies |
| Nothing anywhere | Training or invention. Publish the fact clearly |

## Step 4. Fix our own sources, quickest first

1. Correct the live page that should answer the question. Right fact in the first sentence of its section, with scope and an "updated" date.
2. Redirect the old page permanently to the current one. Do not leave it up with a small note.
3. Correct markup, meta description, FAQ and alt text.
4. Replace PDFs at the same address, or redirect them.
5. For dated posts, leave the history and add a line at the top. "Prices changed in [month year]. See [current page]."
6. Update every profile we control.
7. Ask Google and Bing to recrawl the changed addresses.

**Write the right fact so it can be lifted.** "[Brand]'s Starter plan costs [price] a month as of [month year]." Do not write "it is no longer $29", because an engine may keep the figure and lose the "no longer". Put old figures only where history needs them. `references/wording.md` has a sentence for each common situation.

## Step 5. Fix other people's sources

Order by whether the engine linked it, then by how easily it can change.

| Holder | Route |
|---|---|
| Directory or review site | Claim the profile, edit, or use "suggest an edit" |
| Blog or publisher | Short correction request with proof |
| Partner | Direct message |
| Competitor's page | Polite request with proof. If refused, answer with our own dated page |
| Forum | One honest reply with disclosure |
| Wikipedia | Request on the talk page, with an independent source, connection declared |
| Wikidata | Correct with reference, connection declared |

**Request to adapt, for the person to send**

```
Hi [name],

Your page [address] says "[exact words]". That was right until [date]. It is now [right fact], as shown at [link].

Could you update it? Thank you either way.
[Name, role]
```

One follow up after about two weeks, then move on to corroboration. Versions for review sites, rivals, forums, vendors and Wikipedia are in `references/wording.md`.

## Step 6. Add corroboration

Our working view is that several independent pages that agree make it easier for the right fact to be found than one page does. It is not proven for any engine. Choose two or three that people would really use.
- Pricing or facts page with a date.
- A change notice, "What changed in March".
- An FAQ answer.
- Release notes, a partner page, a register entry.
- A review profile description.

Same figure, same scope, natural wording. Do not publish ten pages saying it.

## Step 7. Use the feedback routes

- Thumbs down on the answer, with one sentence and a link to proof.
- "Feedback" or "Report" on AI Overviews.
- The vendor's form for content about a person or legal issues.
- Log the date. Treat it as a signal, not a fix.

## Step 8. Recheck

| Source type | When to look again |
|---|---|
| Live search answer, our page fixed | After recrawl, then every week or two |
| Third party page fixed | After it changed, then the same |
| No source shown | Monthly, and after each new model version |

Practitioner estimates, not promises. Use the same question and conditions as step 1. Close a row when it is right in three runs on two dates. Reopen it if the wrong claim comes back.

If it is still wrong after the sources changed, search for a copy you missed. Then check the engine can fetch the corrected page with `ai-crawler-access`.

## Look where a careless pass does not

- The page the engine linked may be ours, in an old version on another subdomain.
- Price text inside a comparison image.
- An affiliate or reseller page with last year's offer.
- A sister brand's page.
- Our own chatbot repeating the error.
- Video descriptions and pinned comments.
- A second wrong fact in the same answer that nobody mentioned.

## Score the response

| Category | Points |
|---|---|
| Error logged exactly, repeated runs | 15 |
| Right fact confirmed with proof | 15 |
| Every own copy found and fixed or listed | 30 |
| Third party sources found, requests drafted | 20 |
| Corroboration in place | 10 |
| Recheck dates set | 10 |

Pass is 80 as a starting value you can change. An error is not closed by score, only by the recheck.

## Ask only when it changes the work

- "What is the right fact, and where is it shown?" Always, unless the person already said it.
- "Can we redirect the old page?" Recommend yes.
- "Who holds the login to [profile]?" Only for profiles that carry the error.

## Done when

- Each error has a row with date, engine, exact claim and right fact.
- Searching the site for the wrong claim returns only dated history.
- Every line for this type of error is marked hit, clear or not checked, and lines Z1 to Z7 passed for each closed row.
- Requests are drafted for each outside source.
- Recheck dates are set, and each row says open or closed.

## Write up

**Verdict (two lines).** Where the error comes from, and what to fix first.

**Error log (table)**

| Id | Date seen | Engine | Question | Wrong claim, exact | Right fact | Source | Harm | Status |
|---|---|---|---|---|---|---|---|---|

**Sources found (table)**

| Source | Ours or theirs | Exact words | Fix | Who | Effort |
|---|---|---|---|---|---|

**Drafts (text blocks).** New wording for our pages, requests for others.

**Recheck plan (table).** Engine, question, dates.

**Still open (bullets).**

## Illustration

*A public case. In February 2023, Google's Bard was shown in Google's own promotional material saying the James Webb Space Telescope took the first pictures of a planet outside our solar system. Astronomers pointed out that a European telescope had done so in 2004. The European Southern Observatory's [release of September 2004](https://www.eso.org/public/news/eso0428/) shows the image and calls the object a candidate planet. The Bard part rests on press reports of the time.*

- **Type.** Right subject, wrong scope. Webb had taken its own first image of such a planet in 2022, which is a smaller claim than being the first ever.
- **Lesson.** A sentence that is true only with one small word, here "its", is easily repeated without it.
- **Fix for a brand.** Not "our first carbon neutral factory" but "[Brand]'s first carbon neutral factory opened in [year]. Other makers had them earlier." The scope survives being cut.

## Hand-offs

- `entity-building` for mix ups and wrong categories.
- `ai-visibility-baseline` to add the question to the fixed set.
- `citation-tracking` for monthly rechecks.
- `brand-mentions` when the right fact lacks independent sources.
