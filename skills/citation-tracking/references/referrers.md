# AI referrer hosts

Checked December 2026. New assistants appear often, so review the list each quarter.

| Assistant | Referrer host to match |
|---|---|
| ChatGPT | chatgpt.com, chat.openai.com |
| Perplexity | perplexity.ai |
| Claude | claude.ai |
| Gemini | gemini.google.com |
| Copilot | copilot.microsoft.com |
| Others | you.com, phind.com, kagi.com, poe.com |

Google AI Overviews and AI Mode clicks arrive as normal Google search traffic. Use the Search Console AI feature report for impressions where it is available.

## Analytics segment rule

Session source matches this regular expression.

```
chatgpt\.com|chat\.openai\.com|perplexity\.ai|claude\.ai|gemini\.google\.com|copilot\.microsoft\.com|you\.com|phind\.com|kagi\.com|poe\.com
```

Build it as a custom channel group named "AI assistants" placed above Referral, so these sessions stop hiding inside referral traffic.

## Report table

| Month | Questions run | Share cited | Share mentioned | Primary citations | AI sessions | AI conversions | AI feature impressions |
|---|---|---|---|---|---|---|---|
