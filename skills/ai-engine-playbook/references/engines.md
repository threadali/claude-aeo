# Where each engine finds pages

Written from working knowledge in December 2026, not checked line by line against vendor pages. Vendors change crawlers, partners and reports often, so confirm on each vendor's own help pages before a client decision. The "tends to cite" column is a practitioner estimate from our own work, not a published rule.

| Engine | Where it finds pages | Check first | Tends to cite | Where results show |
|---|---|---|---|---|
| Google AI Overviews | Google's search index | The page is indexed in Google and carries no `nosnippet` or `max-snippet:0` | Pages that already rank for the question and its sub questions | Search Console, and normal Google search traffic in analytics |
| Google AI Mode | Google's search index, with a wider spread of sub questions | Same as AI Overviews | Pages with depth across the sub questions, often different pages from AI Overviews | Search Console, and normal Google search traffic in analytics |
| Gemini app | Google Search, used to ground answers | Indexed in Google. Google-Extended decides use for Gemini training and grounding | Much the same sources as Google's search features | Referrer gemini.google.com |
| ChatGPT search | Pages found by OAI-SearchBot plus partner search indexes, Bing among them | OAI-SearchBot and ChatGPT-User allowed in robots.txt and at the firewall. Key pages indexed in Bing | Brand facts that agree across several sources, review and reference sites | Referrer chatgpt.com |
| Perplexity | Pages found by PerplexityBot, plus live fetches by Perplexity-User | Both agents allowed in robots.txt and at the firewall | Fresh, specific pages with clear sourcing, and community threads | Referrer perplexity.ai |
| Microsoft Copilot | The Bing index | Key pages indexed in Bing. Verify the site in Bing Webmaster Tools and submit the sitemap to check | Pages that rank in Bing | Referrer copilot.microsoft.com, and Bing Webmaster Tools reports where your account shows them |
| Claude | Web search results, plus pages fetched by Claude-SearchBot and Claude-User | Both agents allowed in robots.txt and at the firewall | Pages with a direct answer and named sources | Referrer claude.ai |

## Reading the table

- Two engines may share a supply line. A fix in Bing may help in both Copilot and ChatGPT search. Log both to find out.
- A brand that shows in Perplexity and not in ChatGPT search or Copilot should check Bing first.
- A brand that shows in Google's AI features and nowhere else should check the firewall for blocked AI agents.
- A brand that shows nowhere should start with `aeo-audit`, not with one engine.

## Limiting use in Google's AI features

| Control | What it does | What else it removes |
|---|---|---|
| `nosnippet` on the page | Keeps the page's text out of AI Overviews and AI Mode | The normal search snippet too |
| `max-snippet` with a number | Caps how much text can be shown | Shortens the normal snippet to the same cap |
| `data-nosnippet` on one element | Keeps that part of the page out | That part of the normal snippet |
| `noindex` | Removes the page from Google Search and its AI features | All search traffic to the page |
| Google-Extended in robots.txt | Stops use for Gemini training and grounding | Nothing in Google Search or AI Overviews |

Blocking Googlebot to leave AI Overviews removes the site from Google Search. Never suggest it.
