# AI agents and what they do

Checked on 26 December 2026 against each vendor's own crawler page, listed at the end of this file. The one exception is Bytespider. Vendors rename and split agents often, so confirm on each vendor's crawler page before you change a client's rules.

| Vendor | Agent | Purpose | Default on marketing content | How to verify a real visit |
|---|---|---|---|---|
| OpenAI | OAI-SearchBot | Surfaces sites in ChatGPT search. A site that opts out is not shown in search answers, though it can still appear as a plain link | Allow | `openai.com/searchbot.json` |
| OpenAI | ChatGPT-User | Fetches a page when a person's request needs it. OpenAI says it does not decide what may appear in search | Allow | `openai.com/chatgpt-user.json` |
| OpenAI | GPTBot | Collects pages for model training | Your choice | `openai.com/gptbot.json` |
| Anthropic | Claude-SearchBot | Improves the quality of search results in Claude | Allow | IP list linked from Anthropic's help page |
| Anthropic | Claude-User | Fetches a page when a person asks about it | Allow | Same list |
| Anthropic | ClaudeBot | Collects pages for model training | Your choice | Same list |
| Perplexity | PerplexityBot | Surfaces and links sites in Perplexity results. Not used for training foundation models | Allow | `perplexity.ai/perplexitybot.json` |
| Perplexity | Perplexity-User | Fetches a page when a person asks about it | Allow | `perplexity.ai/perplexity-user.json` |
| Google | Googlebot | Search index, which also feeds AI Overviews and AI Mode | Allow | Reverse DNS, or Google's IP list |
| Google | Google-Extended | A control token for training and grounding in Gemini Apps and Vertex AI, not a crawler. No effect on Google Search | Your choice | Never appears in logs |
| Microsoft | Bingbot | Bing index, which Microsoft says Copilot searches | Allow | Reverse DNS, Bing's verify tool or `bing.com/toolbox/bingbot.json` |
| Apple | Applebot | Siri, Spotlight and Safari search features | Allow | Reverse DNS, or Apple's IP list |
| Apple | Applebot-Extended | A control token for Apple model training | Your choice | Never appears in logs |
| DuckDuckGo | DuckAssistBot | Fetches pages live for its AI assisted answers. Not used for training | Allow | IP list published by DuckDuckGo |
| Mistral | MistralAI-Index | Indexes pages for search in Mistral's products. Not used for training | Allow | IP list on Mistral's crawler page |
| Mistral | MistralAI-User | Fetches a page when a person asks about it | Allow | IP list on Mistral's crawler page |
| Mistral | MistralAI-Training | Collects pages for model training | Your choice | No list published |
| Amazon | Amzn-SearchBot | Search in Amazon products such as Alexa. Not used for training | Allow | IP list on Amazon's crawler page |
| Amazon | Amzn-User | Fetches a page when a person asks about it | Allow | IP list on Amazon's crawler page |
| Amazon | Amazonbot | Improves Amazon products and may train models | Your choice | IP list on Amazon's crawler page |
| Meta | meta-webindexer | Improves search in Meta AI, which can cite the page | Allow | See Meta's crawler page |
| Meta | meta-externalfetcher | Fetches a page when a person asks about it | Allow | See Meta's crawler page |
| Meta | meta-externalagent | Collects pages for model training and product indexing | Your choice | See Meta's crawler page |
| Common Crawl | CCBot | An open crawl that model builders can train on | Your choice | Reverse DNS, or `index.commoncrawl.org/ccbot.json` |
| ByteDance | Bytespider | Reported to collect pages for model training. We could not open an official page, so treat this row as unconfirmed | Your choice | No reliable method known |

Blocking Google-Extended does not remove a site from Google Search or AI Overviews. Names such as Anthropic-AI and Claude-Web still sit in many files and are no longer on Anthropic's page.

Google and Microsoft have announced a shared robots.txt token, `__usage_ai-training`, for refusing AI training. Microsoft says it reads it from 1 February 2027 and Google says early 2027.

## What the vendors say about robots.txt

| Kind of agent | Follows robots.txt | What to do when the page must stay private |
|---|---|---|
| Search and training crawlers from the vendors above | They say they do | robots.txt is enough for honest crawlers |
| Fetches made because a person asked | Differs by vendor. OpenAI, Amazon and Meta say theirs may not follow it, Perplexity says its own generally ignores it, Anthropic says Claude-User follows it | Use a login or a firewall rule |
| Control tokens | Read by the vendor when deciding how to use content already fetched | Nothing more is possible in robots.txt |
| Scrapers that hide who they are | No | Firewall and rate limits |

## Policy patterns to paste

### Allow search, block training

```
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
User-agent: Perplexity-User
User-agent: DuckAssistBot
User-agent: MistralAI-Index
User-agent: MistralAI-User
User-agent: Amzn-SearchBot
User-agent: Amzn-User
User-agent: meta-webindexer
User-agent: meta-externalfetcher
Allow: /
Disallow: /admin/

User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: CCBot
User-agent: meta-externalagent
User-agent: MistralAI-Training
User-agent: Amazonbot
User-agent: Bytespider
Disallow: /

User-agent: *
Allow: /
Disallow: /admin/

Sitemap: https://<domain>/sitemap.xml
```

### Allow everything except private areas

```
User-agent: *
Disallow: /admin/

Sitemap: https://<domain>/sitemap.xml
```

### Allow search on the free section only (publisher)

```
User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: PerplexityBot
Allow: /free/
Disallow: /
```

A crawler that finds its own group ignores the `*` group, so repeat every private path in each group that allows access.

## Firewall allow entry, what to ask the administrator for

1. Allow the named search and user agents when the vendor's IP list or reverse DNS confirms them.
2. Skip the challenge step for those verified agents only. Keep it for unverified copies of the same name.
3. Put the allow entry above any "block AI bots" rule, because the first match often wins.
4. Refresh the IP lists on a schedule. Vendors change them.
5. Keep a log view filtered to these agents, so the next audit can read real visits.

## Reading a server log

Count requests per agent, then status codes per agent, then the pages each fetched. Three patterns matter.

| Pattern | Meaning |
|---|---|
| Search agents fetch robots.txt and nothing else | They were told no, or found nothing linked |
| Search agents get many 403 or 429 replies | The edge blocks real agents. This outranks any test of your own |
| User agents fetch one page again and again | People are asking assistants about it. Keep that page current first |

## Sources, opened on 26 December 2026

| Vendor | Page |
|---|---|
| OpenAI | [Crawlers overview](https://developers.openai.com/api/docs/bots) |
| Anthropic | [Crawling and how to block it](https://support.claude.com/en/articles/8896518) |
| Perplexity | [Perplexity crawlers](https://docs.perplexity.ai/guides/bots) |
| Google | [Google-Extended](https://developers.google.com/crawling/docs/google-extended), [how Google reads robots.txt](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) and [the Search generative AI control](https://support.google.com/webmasters/answer/16908024) |
| Microsoft | [New training and grounding preferences](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/) |
| Apple | [About Applebot](https://support.apple.com/en-us/119829) |
| Mistral | [Mistral crawlers](https://docs.mistral.ai/robots) |
| Amazon | [Amazonbot](https://developer.amazon.com/amazonbot) |
| Rendering | [Anthropic's web fetch tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool) |
| robots.txt standard | [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) |

DuckDuckGo, Meta and Common Crawl were read on their own crawler pages on the same day.
