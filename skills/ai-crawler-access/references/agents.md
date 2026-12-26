# AI agents and what they do

Table dated December 2026 and written from the vendors' public crawler documentation. Vendors rename and split agents often, so confirm on each vendor's crawler page before you change a client's rules.

| Vendor | Agent | Purpose | Default on marketing content | How to verify a real visit |
|---|---|---|---|---|
| OpenAI | OAI-SearchBot | Finds pages to cite in ChatGPT search | Allow | IP list published by OpenAI |
| OpenAI | ChatGPT-User | Fetches a page when a person asks about it | Allow | IP list published by OpenAI |
| OpenAI | GPTBot | Collects pages for model training | Your choice | IP list published by OpenAI |
| Anthropic | Claude-SearchBot | Finds pages to cite in Claude answers | Allow | See Anthropic's crawler help page |
| Anthropic | Claude-User | Fetches a page when a person asks about it | Allow | See Anthropic's crawler help page |
| Anthropic | ClaudeBot | Collects pages for model training | Your choice | See Anthropic's crawler help page |
| Perplexity | PerplexityBot | Finds pages to cite in Perplexity answers | Allow | IP list published by Perplexity |
| Perplexity | Perplexity-User | Fetches a page when a person asks about it | Allow | IP list published by Perplexity |
| Google | Googlebot | Search index, which also feeds AI Overviews and AI Mode | Allow | Reverse DNS, or Google's IP list |
| Google | Google-Extended | A control token for Gemini training and grounding, not a crawler | Your choice | Never appears in logs |
| Microsoft | Bingbot | Bing index, which feeds Copilot and other assistants | Allow | Reverse DNS, or Bing's verify tool |
| Apple | Applebot | Siri, Spotlight and Safari search features | Allow | Reverse DNS |
| Apple | Applebot-Extended | A control token for Apple model training | Your choice | Never appears in logs |
| DuckDuckGo | DuckAssistBot | Fetches pages for its AI assisted answers | Allow | IP list published by DuckDuckGo |
| Mistral | MistralAI-User | Fetches a page when a person asks about it | Allow | See Mistral's crawler page |
| Amazon | Amazonbot | Alexa answers and model training | Your choice | Reverse DNS |
| Meta | meta-externalagent | Collects pages for model training and AI products | Your choice | See Meta's crawler page |
| Common Crawl | CCBot | An open crawl that many model builders train on | Your choice | IP list published by Common Crawl |
| ByteDance | Bytespider | Collects pages for model training | Your choice | No reliable method known |

Blocking Google-Extended does not remove a site from Google Search or AI Overviews.

## What the vendors say about robots.txt

| Kind of agent | Follows robots.txt | What to do when the page must stay private |
|---|---|---|
| Search and training crawlers from the vendors above | They say they do | robots.txt is enough for honest crawlers |
| Fetches made because a person asked | Differs by vendor. OpenAI and Perplexity say their user fetches may not follow it, Anthropic says its user agent does | Use a login or a firewall rule |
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
User-agent: MistralAI-User
Allow: /
Disallow: /admin/

User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: CCBot
User-agent: meta-externalagent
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
