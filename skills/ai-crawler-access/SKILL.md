---
name: ai-crawler-access
description: Check and fix whether AI answer engines can actually fetch, read and cite a site, covering robots.txt rules for AI crawlers, search bots versus training bots, CDN and firewall blocks, JavaScript rendering, noindex and snippet controls, and Bing plus Google indexing. Use when asked if ChatGPT, Perplexity, Claude, Copilot, Gemini or Google AI Overviews can see a site, why a site never gets cited, how to block AI training but stay citable, what to put in robots.txt for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot or Google-Extended, or whether llms.txt is worth adding.
metadata:
  version: 1.1.0
---

# AI crawler access

No page gets cited if the engine cannot fetch it. This is gate zero, so check it before any content work and report it first.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Read robots.txt** at the root. List every rule that names an AI agent and every wildcard rule that would catch one.
2. **Sort the agents into two groups.** Search and retrieval agents fetch pages to answer a live question and cite them. Training agents collect pages for model training. The current split is in `references/agents.md`. Recheck the vendor pages before a client decision, because names change.
3. **Apply the default.** Allow every search and retrieval agent on public marketing and help content. Block training agents only when the client has a content protection reason, and write that reason down. Blocking a training agent does not remove a site from live answers. Blocking a search agent does.
4. **Test the edge, not only the file.** A CDN, firewall or bot protection rule can return 403 or a challenge page to an agent that robots.txt allows. Request a key page with each search agent's user agent string and record the status code and whether real content came back. If you cannot send requests, ask the person to run the check and mark it "not checked".
5. **Check what the agent receives.** Fetch the raw HTML without running scripts. The main answer, headings and FAQ must be in that HTML. Content that appears only after JavaScript runs is often invisible.
6. **Check page level blocks.** No noindex, no `nosnippet` or `max-snippet:0` on pages meant to be quoted, no login wall or interstitial over the answer.
7. **Check both indexes.** The site should be verified in Google Search Console and Bing Webmaster Tools with a current sitemap in each. Several assistants build on the Bing index, so a site missing from Bing loses them.
8. **Decide on llms.txt last.** Treat it as optional tidiness for sites with large documentation. Google has said its search features do not use it. It is never a fix for a citation problem. When the person wants one, write it with `llms-txt`.

## Output format
A table with the columns agent, purpose (search or training), robots.txt verdict, edge test result, action. Then rendering, page level blocks and indexing, each pass or fail with the fix. End with the robots.txt block to paste, and a one line verdict.

## Rules that matter
- Never block search agents by accident with a broad `User-agent: *` rule. Name the agents you allow.
- Every change to robots.txt or the firewall is a draft for the person to apply. Do not deploy it.
- Report what you tested and what you could not test. A robots.txt that looks fine proves nothing about the edge.
