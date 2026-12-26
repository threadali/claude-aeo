---
name: ai-engine-playbook
description: Work out what is different about getting cited in one named AI engine, covering where ChatGPT search, Perplexity, Google AI Overviews, Google AI Mode, Gemini, Microsoft Copilot and Claude each find their pages, which crawler and index to check first, what to test about its habits and how to measure it. Use when asked how to rank in ChatGPT, how to show up in Perplexity, how to appear in Google AI Overviews or AI Mode, how to get into Copilot, Gemini or Claude answers, why a brand shows in one AI engine and not in another, how to opt out of AI Overviews, or which AI engine to work on first.
metadata:
  version: 2.0.0
---

# AI engine playbook

Most of the work is the same for every engine. The page must be reachable, the answer clean, the proof real and the brand vouched for by others. What differs is where each engine gets its pages. When a brand shows in one engine and not in another, we look at that engine's supply of pages before the content. That is a working order, not a law, and step 2 tests it.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Check public access, index presence and cited pages for the named engine.
- Draft fixes and hand over prompts.

**Ask first**
- Any opt out. It removes more than most people expect.
- Verifying the site in a webmaster tool, which needs the owner's account.

**Never**
- Promise placement in any engine.
- Build a separate page, or an AI only version, for each engine. One good page serves all.
- Suggest blocking Googlebot to leave AI Overviews.
- State a habit of an engine as fact when it is an estimate. The engine's own answers to the person's questions outrank any table.
- Say an answer was checked when it was not.

Hidden text, planted mentions and similar tricks get one plain warning. The client decides.

## Know the case first

| Question asked | Path |
|---|---|
| "How do we get into [engine]?" | Steps 1 to 6 for that engine |
| "Why this one and not that one?" | Compare the supply of both, step 2 first |
| "Which engine first?" | The choice table below |
| "How do we get out of AI Overviews?" | The opt out section |
| "Absent everywhere" | Stop. Run `aeo-audit` |

**Which engine first**

| Condition | Start with |
|---|---|
| Analytics shows AI visits | The engine that already sends the most, if those visits do something useful |
| Customers name an assistant | That one |
| Site ranks well in Google, no other data | Google's AI features, because the work builds on what exists |
| Buyers work inside Microsoft 365 | Copilot, through Bing |
| Researchers, developers or heavy comparers | Perplexity, ChatGPT search or Claude |
| Site has little ranking anywhere | None yet. Search basics first, with narrow questions |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Engine and 5 to 20 questions | Yes | Scope | Draft from the offer |
| What the engine shows today | Helps most | The real gap | "not checked", and hand over prompts |
| robots.txt and firewall state | Yes | Access | Read robots.txt, mark the firewall "not checked" |
| Search Console | For Google | Indexing, queries | "skipped: no Search Console" |
| Bing Webmaster Tools | For Copilot, and useful for ChatGPT search | Indexing, AI performance report | "skipped: no Bing access" |
| Analytics | Helps | Visits by assistant | "skipped: no analytics" |

Vendor help pages outrank articles about them. `references/engines.md` names the vendor page behind each line and the day it was read. Confirm a line on the vendor's page before a client spends money on it.

## Step 1. See what the engine does today

- Ask each question in a new chat, logged out or in a clean account, two or three times.
- Note whether it searched, which pages it cited, whether the brand is named, and how.
- Sort cited pages by type.

| Type most cited | The gap is | Skill |
|---|---|---|
| Brand sites like ours | On our page, or our access | `answer-block-rewrite` |
| Review sites and lists | Off site | `brand-mentions` |
| Forums and video | Off site, people's own words | `brand-mentions` |
| News | A story or data | `information-gain` |
| Reference and official pages | Hard to replace. Aim at a narrower question | `fan-out-map` |
| Same page for most questions | Get included there | `brand-mentions` |

## Step 2. Check that engine's supply line

| Engine | Check in this order |
|---|---|
| Google AI Overviews and AI Mode | Indexed in Google, snippet allowed, site not excluded under Settings, Search generative AI in Search Console, then its position for the question or a sub question |
| Gemini app | Indexed in Google, then whether Google-Extended is blocked |
| ChatGPT search | OAI-SearchBot allowed in robots.txt and at the firewall, then indexed in Bing, then ChatGPT-User not refused |
| Perplexity | PerplexityBot and Perplexity-User allowed at the firewall, then page freshness |
| Copilot | Indexed in Bing, verified in Bing Webmaster Tools, no `noarchive`, `nocache` or `ai-grounding` limit nobody chose |
| Claude | Claude-SearchBot and Claude-User allowed, answer in raw HTML |

The table is the short form. `references/engine-checks.md` has the numbered lines, seven that every engine shares and then a group for each engine, with the place to look, the fault and the fix. It ends with five questions for an assistant that is not listed.

**Bing in 20 minutes, since many owners never opened it**
1. Sign in to Bing Webmaster Tools and import the site from Search Console, or verify by DNS.
2. Submit the sitemap.
3. Inspect five key pages. Note indexed or not, and the reason.
4. Read the crawl errors and the robots tester.
5. Open the AI performance report, if the account shows it. Note pages cited and grounding queries.
6. Turn on IndexNow if the site's platform has a switch for it.

**Read the result**

| Pattern | Likely reason |
|---|---|
| In Perplexity, not in ChatGPT search or Copilot | OpenAI's agents are blocked, or Bing does not have the pages |
| In Google's AI features, nowhere else | A firewall refuses other AI agents |
| In Copilot, not in ChatGPT search | OAI-SearchBot is blocked, or ChatGPT answered without searching |
| In ChatGPT, not in Google's AI features | Weak Google ranking, or a snippet control |
| Named without any source | The model knows the brand. Citations are a separate job |
| Right on desktop, absent on the phone | Different result sets. Test the one customers use |

Patterns point to a check. They do not prove a cause.

## Step 3. Fix in this order

1. **Supply.** `ai-crawler-access`. Nothing below matters until this passes.
2. **Answer on the page.** `answer-block-rewrite` or `answer-first-writing`.
3. **Identity.** `entity-building`.
4. **Outside sources this engine cites.** `brand-mentions`.
5. **Schema and llms.txt.** Only after the rest, for clarity and tidiness.

For a plan by day, the choice of the first pages, answers to common claims and the points where the work should stop, use `references/first-month.md`.

## Step 4. Work the engine's own emphasis

What each engine tends to reward is not documented, apart from the few lines quoted in `references/engines.md`. The rows below are ideas to test. Before acting on a row, look at ten of that engine's answers to your own questions and see whether it holds there. Use it to choose between two good options, never to skip a basic.

| Engine | What to test | Practical move |
|---|---|---|
| Google AI Overviews | Whether pages that already rank, with a clear passage, are the ones cited | Improve pages in the top results first |
| Google AI Mode | Whether it draws on a wider spread of sub questions | Cover the map in depth, link related answers |
| Gemini app | Whether it stays close to Google's results | Same as above |
| ChatGPT search | A close match to the question and recent facts, which OpenAI does name. Whether brand facts that agree in several places help | Answer the exact question, keep facts current, align profiles with the site |
| Perplexity | Whether fresh, specific, well sourced pages and community threads are cited | Date the page honestly, name sources in the text |
| Copilot | Whether it cites what ranks in Bing | Exact titles, clean structure, Bing index health |
| Claude | Whether a direct answer with named sources is cited | State the limit and the source beside the claim |

## Step 5. Measure in that engine only

- Same questions, same conditions, month to month, with `citation-tracking`.
- Record the engine's model or mode name each time.
- A gain in one engine says nothing about another.
- For Google's AI features, use the generative AI report in Search Console. It shows clicks and impressions by page, country, date and device. It has no queries and leaves out the Gemini app. In analytics these clicks are inside organic traffic.
- For the others, use the referrer hosts, and remember many visits carry none.

## Leaving Google's AI features

Ask what the owner wants to protect, then show what each control costs.

| Goal | Control | Also removes |
|---|---|---|
| Keep the whole site out and stay in Search | The Search generative AI setting in Search Console, set to exclude | AI Overviews, AI Mode and the generative features in Discover. Google says it does not change ranking in the rest of Search |
| Keep one paragraph out | `data-nosnippet` on that element | That part of the normal snippet |
| Keep a page's text out | `nosnippet` | The page's whole snippet, and the featured snippet |
| Limit how much is shown | `max-snippet` with a number | Longer normal snippets |
| Leave Search as well | `noindex` | All Google search traffic to the page |
| Stay in Search, out of Gemini training and grounding | Google-Extended in robots.txt | Nothing in Search or AI Overviews |

The site setting reached every property on 31 August 2026 and takes one to two days to act. When only some pages matter, test a page level control on a few of them first, with clicks noted before and after. Read Google's page on these controls before acting.

## Score one engine

| Category | Points | Full marks |
|---|---|---|
| Supply | 40 | Allowed, fetched and indexed where this engine looks |
| Page answers | 25 | Target pages score 8 or more on the `aeo-audit` checklist |
| Outside sources | 20 | Present on most pages this engine cites |
| Identity | 10 | Described correctly by this engine |
| Measured | 5 | Fixed questions, monthly |

The points, the pass at 70 and the supply line at 30 are starting values, so change them to fit the client. With supply under 30, no other work starts. Not checked parts are left out of the total and named.

## Look where a careless pass does not

- A security plugin's own list of "bad bots".
- A robots.txt group for one OpenAI agent that people assume covers all three.
- Bing holding an old version of the site after a move.
- The engine answering from memory while everybody debates sources.
- Testing from the office, signed in, with memory on.
- Country versions of the site, with the wrong one indexed.

## Ask only when it changes the work

- "Which assistant do your customers mention?" Recommend asking the last ten. Assume Google first.
- "Who can open Bing Webmaster Tools and the firewall?" Only when the supply check points there.

## Done when

- The named engine has a verdict with one gap.
- Every shared line and every line in the engine's group is pass, fail or "not checked".
- Access and index fixes come before content and mention work in the list.
- The person has the exact prompts for anything not run.
- Measurement for this engine is set up apart from the rest.

## Write up

**Verdict (one line).** The gap for this engine.

**Supply line (table)**

| Check | Result | Proof | Fix |
|---|---|---|---|

**What the engine cites now (table),** or "not checked" with the prompts.

| Question | Cited pages | Type | Are we there |
|---|---|---|---|

**Fix list (table)**

| No. | Fix | Skill | Effort | Expected effect |
|---|---|---|---|---|

**How it will be measured (one or two bullets).**

**Still open (bullets).**

## Illustration

*An invented heating installer, to show why page types matter.*

- Asked "what is a heat pump", an engine may cite an encyclopedia page. A small installer will rarely replace it. The better target is "will a heat pump work with my old radiators".
- Asked "is [brand] worth it", an engine may cite forum threads and reviews. Open the sources to see. No edit of the brand's own page fills that gap. Honest presence where people talk does.
- Same site, two questions, two different jobs. That is why step 1 sorts cited pages by type before anyone writes.

## Hand-offs

- `ai-crawler-access` with the failed checks.
- `ai-visibility-baseline` when no answers have been logged.
- `citation-tracking` with the engine's question ids.
