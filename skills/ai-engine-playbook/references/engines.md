# Where each engine finds pages

Checked on 26 December 2026. A line marked with a letter comes from the vendor's own page, listed at the end. A line with no letter is our observation, so test it on your own questions before a client decision. No vendor publishes how it weighs one page against another.

| Engine | Where it finds pages | Check first | Worth testing, not documented | Where results show |
|---|---|---|---|---|
| Google AI Overviews | Google's search index, with several related searches run for one question (a) | Indexed, allowed a snippet, and the site is included in the Search generative AI control (a, b) | Whether the cited pages also rank for the question or a sub question | Search Console's generative AI report, with no queries in it (c) |
| Google AI Mode | Same (a) | Same (a, b) | Whether it cites other pages than AI Overviews for your questions | Same report (c) |
| Gemini app | Grounding with Google Search where it searches. Google-Extended controls whether your content is used for it (d) | Indexed in Google, and Google-Extended not blocked by accident (d) | Whether its sources resemble those of Google's search features | Referrer gemini.google.com |
| ChatGPT search | Rewritten queries sent to search providers. Bing is named as one for Enterprise and Edu (e, f) | OAI-SearchBot allowed in robots.txt and at the firewall (e, g). Then key pages in Bing | Whether brand facts that agree across sources go with being named | Referrer chatgpt.com, and often `utm_source=chatgpt.com` |
| Perplexity | Its own search, with PerplexityBot as the agent that surfaces sites and Perplexity-User for live fetches (h) | Both agents allowed at the firewall (h) | Whether fresh pages and community threads are cited more for your questions | Referrer perplexity.ai |
| Microsoft Copilot | A generated query sent to Bing search (i) | Key pages indexed in Bing, with no grounding limit set (j) | Whether the cited pages are the ones that rank in Bing | Bing Webmaster Tools' AI performance report, and referrer copilot.microsoft.com |
| Claude | Web search. Anthropic does not name a provider on the page we read. Claude-SearchBot and Claude-User are its agents (k) | Both agents allowed in robots.txt and at the firewall (k) | Whether a direct answer with its source beside it is cited more | Referrer claude.ai |

What two vendors do say about choosing pages.

- OpenAI names how closely a page matches the question, how recent the information is and what the person is trying to do. It says placement cannot be guaranteed (e).
- Google says ordinary search work is what counts, and that llms.txt, special schema, cutting text into chunks and writing in a special way for AI are not needed (a).

## Reading the table

- Two engines may share a supply line. A fix in Bing may help in both Copilot and ChatGPT search. Log both to find out.
- A brand that shows in Perplexity and not in ChatGPT search or Copilot should check OpenAI's agent and Bing first.
- A brand that shows in Google's AI features and nowhere else should check the firewall for blocked AI agents.
- A brand that shows nowhere should start with `aeo-audit`, not with one engine.

## Limiting use in Google's AI features

| Control | What it does | What else it removes |
|---|---|---|
| Search generative AI setting in Search Console | Takes the whole site out of AI Overviews, AI Mode and the generative features in Discover, within one to two days | Nothing in the rest of Search. Google says it is not a ranking signal there |
| `nosnippet` on the page | Keeps the page's text out of AI Overviews and AI Mode | The normal search snippet too |
| `max-snippet` with a number | Caps how much text can be shown or used | Shortens the normal snippet to the same cap |
| `data-nosnippet` on one element | Keeps that part of the page out | That part of the normal snippet |
| `noindex` | Removes the page from Google Search and its AI features | All search traffic to the page |
| Google-Extended in robots.txt | Stops use for training and grounding in Gemini Apps and Vertex AI | Nothing in Google Search or AI Overviews |

Blocking Googlebot to leave AI Overviews removes the site from Google Search. Never suggest it. A page level control works only when Google may crawl the page and read it.

## Limiting use in Microsoft's AI features

| Control | What it does | Dates |
|---|---|---|
| `ai-grounding:disallow` for Bingbot, in a meta tag or the `X-Robots-Tag` header | Limits use of the page in AI answers | Read from 1 February 2027 |
| `ai-training:disallow` in the same places, or `__usage_ai-training` in robots.txt | Refuses use for training | Read from 1 February 2027 |
| Grounding preferences in Bing Webmaster Tools | A temporary setting until the tags are read | Open since 15 December 2026, ends 30 September 2027 |
| `noarchive` and `nocache` | The older limits | No longer read for this after 1 March 2027 |

## Sources, opened on 26 December 2026

| Letter | Page |
|---|---|
| a | [Google's guide to generative AI features in Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) |
| b | [Search generative AI control](https://support.google.com/webmasters/answer/16908024) |
| c | [Generative AI performance report](https://support.google.com/webmasters/answer/16984139) |
| d | [Google-Extended](https://developers.google.com/crawling/docs/google-extended) |
| e | [ChatGPT search](https://help.openai.com/en/articles/9237897) |
| f | [ChatGPT search for Enterprise and Edu](https://help.openai.com/en/articles/10093903) |
| g | [OpenAI crawlers](https://developers.openai.com/api/docs/bots) |
| h | [Perplexity crawlers](https://docs.perplexity.ai/guides/bots) |
| i | [How Copilot uses web search](https://learn.microsoft.com/en-us/microsoft-365-copilot/manage-public-web-access) |
| j | [Bing's training and grounding preferences](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/) |
| k | [Anthropic crawlers](https://support.claude.com/en/articles/8896518) |

Referrer hosts and the `utm_source` tag are what we see in analytics. No vendor page we read promises them.
