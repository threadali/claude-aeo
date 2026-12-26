# AI referrer hosts

Hosts as we see them in analytics, dated December 2026. The vendor pages we read do not promise them. New assistants appear often, so review the list each quarter against your own referral report.

| Assistant | Referrer host to match | Note |
|---|---|---|
| ChatGPT | chatgpt.com, chat.openai.com | Links often carry `utm_source=chatgpt.com` too. Confirm it in your own data |
| Perplexity | perplexity.ai | Visits from its apps may arrive with no referrer |
| Claude | claude.ai | |
| Gemini | gemini.google.com | Separate from Google Search |
| Copilot | copilot.microsoft.com, copilot.com | Copilot answers inside Bing may arrive as Bing. Click one and look |
| Others | you.com, phind.com, kagi.com, poe.com, chat.mistral.ai, meta.ai, grok.com, chat.deepseek.com | Kagi is a search engine too, so read its visits with care |

Google AI Overviews and AI Mode clicks count as organic search in GA4. Search Console's generative AI report shows them apart.

## Analytics segment rule

Session source matches this regular expression.

```
(^|\.)chatgpt\.com|chat\.openai\.com|perplexity|(^|\.)claude\.ai|gemini\.google\.com|copilot\.microsoft\.com|(^|\.)copilot\.com|(^|\.)you\.com|phind\.com|kagi\.com|(^|\.)poe\.com|chat\.mistral\.ai|(^|\.)meta\.ai|grok\.com|chat\.deepseek\.com
```

Without the `(^|\.)` parts, a short name such as `you.com` also matches unrelated hosts that end in the same letters.

## Set it up in GA4

1. Admin, Data display, Channel groups. Copy the default group instead of editing it.
2. GA4 now has a default channel named AI Assistant. [Google's page](https://support.google.com/analytics/answer/9756891) names ChatGPT, Gemini, Deepseek, Copilot and Grok as examples, and leaves out AI Overviews and AI Mode. It did not name Perplexity or Claude when read on 26 December 2026. Compare it with the list above, and build your own channel only when hosts you care about are missing.
3. Add a channel named "AI assistants". Condition, source matches regex, with the rule above. When the operator needs a full match, put `.*` before and after each host, or choose the partial match option.
4. Drag it above Referral. The first matching channel wins, so below Referral it catches nothing.
5. Open Traffic acquisition, choose the new group, and check that at least one known source landed in it.
6. A custom channel group also applies to past data in reports, so last month is available at once.

Menu names move between releases. When one is missing, search the admin page for "channel groups".

## Export for the script

Traffic acquisition report, session source as the first column, one calendar month, then share and download as CSV. Keep the columns for sessions, engaged sessions and key events. The script skips the comment lines GA4 adds at the top.

## Month by month table

| Month | Questions run | Cited share per engine | Named share per engine | Primary citations | AI sessions | AI conversions | What shipped | Engine changes |
|---|---|---|---|---|---|---|---|---|

## Traps

- A cookie banner that blocks analytics until consent hides part of these visits, often more on mobile.
- The report hides small rows under a privacy threshold when signals are on. A missing assistant may be a hidden row.
- Some assistants open links in an in app browser. Those visits can land in Direct.
- Your own team testing prompts and clicking the links adds visits. Filter internal traffic first.
