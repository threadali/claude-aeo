---
name: citation-tracking
description: Track AI citations and mentions over time and report them in plain language, with a monthly rerun of the question set, share of voice per engine, primary versus supporting citations, AI referral traffic in analytics, AI impressions in Search Console, and a fix list for lost citations. Use when asked to monitor AI visibility, track brand mentions in AI answers, report on AEO or GEO results, track ChatGPT or Perplexity citations, measure AI referral traffic in GA4, explain why a citation was lost, or build an AI search dashboard.
metadata:
  version: 2.0.0
---

# Citation tracking

Answers change week to week, so one good screenshot proves nothing. Tracking means the same questions, the same conditions, every month, plus the visits that AI answers send. The report then says what moved, why it moved and what to do about it.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Compare logs, read analytics exports and open the pages that replaced a citation.
- Draft the report, the analytics segment and the fixes.

**Ask first**
- Changing the question set or the conditions. It breaks the history.
- Creating or editing channel groups in a live analytics property.
- Sending the report to anyone.

**Never**
- Carry last month's result into a question that was not rerun. It is "not checked".
- Give a promise or a target for share of voice, whatever the client asks.
- Call a small move a trend. See the noise table below.
- Add up engines into one score.
- Claim a visit or sale came from a citation because both rose in the same month.

## Know the case first

| Case | What changes |
|---|---|
| First month after a baseline | Report movement only as "early signs". One comparison is not a trend |
| Third month or later | Show the line over time, and judge the work against it |
| Work shipped this month | List what shipped and when, and check whether engines have fetched it yet |
| Nothing shipped | Movement is the market or the engine. Say so |
| Engine changed its model or layout | Mark the month. Compare only with later months |
| Very low traffic site | Lead with answers, not visits. Ten sessions prove nothing |
| Numbers were handed to you | Report exactly those. Anything not mentioned is "not checked this month" |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Last log and this log | Yes | Movement | With one log only, run `ai-visibility-baseline` first |
| Conditions sheet | Yes | Proof that the two are comparable | Ask. If conditions differ, say so in the first lines |
| Analytics export by session source | Helps | Visits and conversions | "skipped: no analytics" |
| Search Console | Helps | The generative AI report, with clicks and impressions from AI Overviews and AI Mode by page, country, date and device | "skipped: no Search Console" |
| Bing Webmaster Tools, AI performance report (public preview) | Helps | Citations counted by Microsoft, with the pages cited | "skipped: no Bing report" |
| Server log | Helps | Whether the engines fetched the new pages | "skipped: no server log" |
| Change log of the site | Helps | Cause | Ask what shipped, once |

When two sources disagree, report both with their names. The answer log and the Bing report count different things and will not match.

## Step 1. Check that the two months compare

- Same question ids and the same wording.
- Same engines, place, account state, search setting and number of runs.
- Runs inside about a week in both months.
- If one condition changed, compare the rest and list the exception.
- If several changed, stop calling it a comparison. Start a new baseline and say why.

Run lines M1 to M12 in `references/month-checks.md`. They cover the quiet faults, such as added questions that lift the total, memory left on, or a rerun with other wording.

## Step 2. Compare

```
python "${CLAUDE_SKILL_DIR}/../ai-visibility-baseline/scripts/visibility_log.py" compare last.csv this.csv --domain <domain> --brand "<Brand>"
python "${CLAUDE_SKILL_DIR}/../ai-visibility-baseline/scripts/visibility_log.py" this.csv --domain <domain> --brand "<Brand>"
```

**Mark each question and engine**

| Mark | Condition |
|---|---|
| Gained | Not cited last time, cited in more than half the runs now |
| Held | Cited both times |
| Lost | Cited last time, not in more than half the runs now |
| Shaky | Differs between runs of the same month. Do not report as gained or lost |
| Never | Not cited either time |
| New rival | A domain that was not there before now leads the answer |

**Class of each citation**

| Class | Condition |
|---|---|
| Primary | The brand is the main answer, or its page is the first source |
| Supporting | One of several sources |
| Mention | Named with no link to the site |

Watch primary share as well as the count. A brand can hold its citation count while sliding from first source to fifth.

Then check the count itself with lines C1 to C9 of `references/month-checks.md`. Broken cited addresses (C6) and wrong pages (C7) are fixed the same day, before any diagnosis.

## Step 3. Separate signal from noise

| What you see | Say |
|---|---|
| Net change of one or two questions in a set of 30 | "Little change" |
| Several moves in both directions | "The mix changed, the level did not" |
| The script says the split would happen by chance more than about 20 times in 100 | "Not yet a trend" |
| Same direction three months running | "A trend", even when each step is small |
| One engine moves alone | Look at that engine's supply first |
| All engines move together | Look at your site, or a widely cited page that changed |

A single important question can still matter. Losing the one question that brings customers goes in the first line, whatever the total does.

## Step 4. Measure visits

Set up the segment once with the rule in `references/referrers.md`. Export session source with sessions, engaged sessions and key events, then run this.

```
python "${CLAUDE_SKILL_DIR}/scripts/referral_share.py" this_month.csv --before last_month.csv
```

- Report sessions, engaged sessions and conversions per assistant.
- List the top five landing pages from assistants, and check each says what the visitor was told.
- Compare engagement with organic search on the same pages, not with the whole site.
- State that counts are a floor. Many answers get no click, and app visits often carry no referrer.
- In analytics, Google AI Overviews and AI Mode clicks sit inside Google organic traffic. Do not guess a split there.
- Take the split from [Search Console's generative AI report](https://support.google.com/webmasters/answer/16984139), open to every property since 31 August 2026. It gives clicks, impressions and click rate, has no queries and leaves out the Gemini app. The same clicks are also in the web totals, so never add the two.
- We often see `utm_source=chatgpt.com` on links from ChatGPT. Check your own campaign fields for it, and do not count the visit twice.
- With fewer than about 30 AI sessions, give the count and no rates.
- Before the figures go into the report, run lines T1 to T10 of `references/month-checks.md`.

## Step 5. Diagnose every lost citation

Open the passage that replaced yours and yours, side by side. Work down `references/why-lost.md`, which tests first whether it was lost at all (W1 to W6), then access (W7 to W13), then your page, theirs and everything outside both. Name one main cause and list the lines you ruled out. No engine publishes its reasons, so write "most likely" unless the cause is a fault you can show, such as a 404.

| What the winner has | Cause | Fix | Skill |
|---|---|---|---|
| A newer date and newer figures | Freshness | Update the facts, then the date | `answer-block-rewrite` |
| A number, table or price you do not give | Specific data | Add it, with source or sample | `information-gain` |
| The answer in its first line, yours lower | Structure | Move the answer up | `answer-block-rewrite` |
| A sub question you skip | Coverage | Add the section | `fan-out-map` |
| It is a review site, list or forum | Independent source | Get included there | `brand-mentions` |
| It is a comparison page | Format | Build a fair one | `comparison-answers` |
| Nothing better than yours | Access or index | Fetch test, index check | `ai-crawler-access` |
| Different sources every run | Instability | Watch another month | none |

Quote both passages in the working notes. "They are more authoritative" is not a cause until every row above was ruled out.

Study two gains as well with lines W31 to W34. Look for what they may share, and try it on one more page before you call it a rule.

## Step 6. Set expectations by engine

| Answer type | When a change usually shows | How sure |
|---|---|---|
| Live search in Perplexity | Soonest, once the page is fetched again | Practitioner estimate |
| ChatGPT and Copilot with search | After the index they use picks up the change | Practitioner estimate |
| Google AI features | After recrawl, and as rankings settle | Practitioner estimate |
| Answers from the model's memory | Only when a new model version is released | Follows from how training works |

Never turn these into a date in a client report. Say when you will look again.

## Look where a careless pass does not

- Questions that quietly dropped out of this month's run.
- Citations that moved to an older or wrong page of your own site.
- The brand still named, now with a warning attached.
- Resellers and directories winning with your own text.
- Bot filters in analytics that remove assistant visits.
- Redirects that strip the referrer or the campaign tag.
- Conversions recorded on another domain, such as a booking tool.

## Step 7. Choose three actions

Only three, so they get done. Pick in this order.

1. A lost question that leads to sales, with a clear cause.
2. A cause that explains several losses at once.
3. A shaky or never question with a weak answer, where you have proof.

Each action has an owner, an effort and the question ids it should move.

## Score the month's tracking

| Category | Points |
|---|---|
| Every question rerun or marked not checked | 25 |
| Conditions unchanged, or the change stated | 20 |
| Every loss has one named cause with both passages read | 25 |
| Visits reported with the floor stated | 10 |
| Three actions with owner and effort | 20 |

Pass is 80 as a starting value you can change. Below it, do not send the report. Fix the gap or name it in the limits line.

## Ask only when it changes the work

- "What went live this month?" Recommend a link to the change log. Assume nothing shipped if there is no reply, and say so.
- "Which three questions matter most to sales?" Recommend the decision stage ones.
- "Did conversion tracking change?" Ask only when conversions jump or vanish.

## Done when

- Every question and engine pair has a mark, or "not checked".
- Totals in the text match the script output.
- Every lost question has a cause and a fix, or "watch another month".
- The report passed lines R1 to R8, and last month's three actions are followed up.
- The report reads clearly to someone who has never heard the term AEO.
- The next run date is written in the sheet, not in the report's last line.

## Write up

The report is the whole reply. Nothing comes before the conclusion and nothing comes after the three actions. Questions from the client, such as a request for a guarantee, are answered inside the report above the actions. A check the sender must make goes into the actions or into one line of limits above them.

1. **Conclusion (two lines).** What happened and what it means for the business.
2. **Share per engine (table)**

   | Engine | Questions | Cited last month | Cited this month | Named this month | Primary | Reading |
   |---|---|---|---|---|---|---|

3. **Gained and lost (table)**

   | Question | Engine | Mark | Who has it now | Main cause | Fix |
   |---|---|---|---|---|---|

4. **Visits from assistants (table)**

   | Assistant | Sessions | Engaged | Conversions | Last month |
   |---|---|---|---|---|

5. **Limits (one or two lines).** Engines not checked, floor on visits, anything that differed.
6. **Client questions, answered.**
7. **Next three actions (numbered).** Action, owner, effort, questions it should move.

Write for a business owner. "Perplexity quoted you on 7 of 30 questions" needs no glossary.

## Illustration

*Larkhall Music, an invented streaming service, with made up numbers to show the reading.*

- **Conclusion.** "Perplexity quoted Larkhall's own pages on 6 of 30 questions, against 8 last month (illustrative). The drop is small, and one lost question about family plans matters."
- **Lost.** "How many people can share a family music plan". The new source is a review site with a comparison table of plans. Main cause, format. Fix, a plain table on the plan page with the limit in the first line.
- **Noise.** Four lost and two gained. A split this uneven happens by chance about 69 times in 100, so the report says "little change overall" and spends its space on the one question.
- **Not said.** That the fix will win the citation back.

## Hand-offs

- Causes go to the skill in the diagnosis table, with both passages.
- Wrong descriptions go to `ai-answer-correction`.
- Every three months, send the full question list back to `answer-gap-grading`, because answers improve and gaps close.
- Repeated loss in one engine goes to `ai-engine-playbook`.
