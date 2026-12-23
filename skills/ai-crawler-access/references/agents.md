# AI agents and what they do

Checked December 2026. Vendors rename and split agents often, so confirm on each vendor's crawler page before you change a client's rules.

| Vendor | Agent | Purpose | Default on marketing content |
|---|---|---|---|
| OpenAI | OAI-SearchBot | Finds pages to cite in ChatGPT search | Allow |
| OpenAI | ChatGPT-User | Fetches a page when a person asks about it | Allow |
| OpenAI | GPTBot | Collects pages for model training | Your choice |
| Anthropic | Claude-SearchBot | Finds pages to cite in Claude answers | Allow |
| Anthropic | Claude-User | Fetches a page when a person asks about it | Allow |
| Anthropic | ClaudeBot | Collects pages for model training | Your choice |
| Perplexity | PerplexityBot | Finds pages to cite in Perplexity answers | Allow |
| Perplexity | Perplexity-User | Fetches a page when a person asks about it | Allow |
| Google | Googlebot | Search index, which also feeds AI Overviews and AI Mode | Allow |
| Google | Google-Extended | A control token for Gemini training and grounding, not a crawler | Your choice |
| Microsoft | Bingbot | Bing index, which feeds Copilot and other assistants | Allow |
| Apple | Applebot and Applebot-Extended | Search features, and a training control token | Allow Applebot, your choice on the token |
| DuckDuckGo | DuckAssistBot | Fetches pages for its AI assisted answers | Allow |
| Mistral | MistralAI-User | Fetches a page when a person asks about it | Allow |
| Amazon | Amazonbot | Alexa answers and model training | Your choice |
| Meta | meta-externalagent | Collects pages for model training and AI products | Your choice |
| Common Crawl | CCBot | An open crawl that many model builders train on | Your choice |
| ByteDance | Bytespider | Collects pages for model training | Your choice |

Blocking Google-Extended does not remove a site from Google Search or AI Overviews.

## robots.txt pattern (allow search, block training)

```
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
User-agent: Perplexity-User
Allow: /
Disallow: /admin/

User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: Applebot-Extended
Disallow: /

User-agent: *
Allow: /
Disallow: /admin/

Sitemap: https://<domain>/sitemap.xml
```

Remove the training block if the client is happy to be in training data. Keep private areas disallowed for everyone. A crawler that finds its own group ignores the `*` group, so repeat every private path in each group that allows access.

## Edge test

```
curl -s -o /dev/null -w "%{http_code}\n" -A "<agent user agent string>" https://<domain>/<key page>/
```

A 200 with real page content passes. A 403, a 429 on the first request, or a 200 that returns a challenge page fails, and the firewall rule needs an allow entry for that agent.
