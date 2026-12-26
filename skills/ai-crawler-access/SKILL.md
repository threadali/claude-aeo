---
name: ai-crawler-access
description: Check and fix whether AI answer engines can actually fetch, read and cite a site, covering robots.txt rules for AI crawlers, search bots versus training bots, CDN and firewall blocks, JavaScript rendering, noindex and snippet controls, and Bing plus Google indexing. Use when asked if ChatGPT, Perplexity, Claude, Copilot, Gemini or Google AI Overviews can see a site, why a site never gets cited, how to block AI training but stay citable, or what to put in robots.txt for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot or Google-Extended.
metadata:
  version: 2.0.0
---

# AI crawler access

No page gets cited if the engine cannot fetch it. This is gate zero, so it runs before any content work and its result goes first in every report. The check follows one request from the crawler to the quote. Is the agent allowed, does the edge let it in, does the HTML hold the answer, may the text be quoted, and is the page in the index the engine reads.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Read robots.txt, sitemaps, page HTML and response headers of the person's public site.
- Send one polite request per agent to a handful of pages the person owns.
- Draft any robots.txt, firewall rule or template change.

**Ask first**
- Any rule that changes who may train on the content. That is a business decision, not a technical one.
- Opening a whole section that is blocked today. It may be blocked for a reason nobody told you.
- Requests to a site the person does not own. Read its robots.txt only, and leave the edge test out.

**Never**
- Deploy a robots.txt, CDN or firewall change. The person applies it.
- Suggest blocking Googlebot to leave AI Overviews. It removes the site from Google Search.
- Report a page as reachable because robots.txt looks fine. The edge is a separate test.
- Serve AI agents different content from people. That is cloaking.
- Log in, solve a challenge page or work around a paywall to finish a test.

## Know the case first

| Case | What changes |
|---|---|
| Marketing, services or SaaS site | Allow every search and user agent on public pages. Training is the owner's choice |
| Publisher or paid content | Training rules matter commercially. Check licensing deals and paywall markup before proposing anything |
| Shop | Watch parameter and filter blocks. A wildcard such as `Disallow: /*?` also blocks variant and tracking addresses |
| Documentation or developer site | Coding agents fetch on demand. Raw text versions of pages help, and login walls on docs hurt |
| Hosted builder (Shopify, Wix, Squarespace, Webflow) | robots.txt may be generated and only partly editable. Find the platform's own AI crawler setting |
| Site behind a CDN with bot protection | The dashboard often has a one click AI block that overrides a friendly robots.txt. Check it before the file |
| Staging or pre launch site | Everything should be blocked. Say so and stop |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Domain and 3 to 5 key page addresses | Yes | The pages that should be cited | Take the home page, the main offer page, pricing and two answer pages from the menu |
| robots.txt text | Yes | The rules | Ask for a paste |
| Raw HTML of the key pages | Yes | What the agent receives | Write "skipped: no page source" and leave rendering as not checked |
| Firewall or CDN event log | Helps most | Proves whether real agents are refused | Write "skipped: no firewall log" |
| Server log with user agents | Helps | Shows which agents came, what they fetched and the status they got | Write "skipped: no server log" |
| Search Console and Bing Webmaster Tools | Helps | Proves indexing | Write "skipped: no webmaster access" |

When sources disagree, trust them in this order. Server or firewall log, then your own request, then the CDN dashboard, then robots.txt. When the log shows refusals the owner cannot explain, ask who manages the firewall instead of guessing.

## Step 1. Read robots.txt

Save the file and run the parser on the key pages. Full page addresses are the safest input.

```
python "${CLAUDE_SKILL_DIR}/scripts/robots_check.py" robots.txt https://<domain>/ https://<domain>/pricing/
```

Then read the file yourself, line by line, and tick each check.

| Check | Good | Fault | Fix |
|---|---|---|---|
| File loads | Status 200, plain text | HTML, a challenge page or a login page comes back | Serve a real text file at the root |
| Server errors | None | A 5xx on robots.txt. Crawlers may treat the whole site as blocked (RFC 9309) | Fix the server error before anything else |
| One file per host | Each subdomain has its own | Rules on `www` assumed to cover `docs` or `blog` | Check every host that holds answers |
| Search and user agents | Allowed on every key page | Named and blocked, or caught by `*` | Give them their own allowed group |
| Groups that name an agent | Repeat the private paths | The agent's own group forgets `/admin/`, because a named group replaces `*` | Repeat every private path in that group |
| Training agents | A deliberate choice, written down | Nobody knows why they are blocked or allowed | Ask, then record the reason |
| Assets | CSS, JavaScript and images fetchable | Theme or asset folder blocked | Allow the folder |
| Wildcards | Cover only junk addresses | `/*?`, `/*.html` or a short prefix such as `/p` that also catches real pages | Lengthen the pattern and test it |
| Blocked and noindexed together | Never both | A crawler that may not fetch the page never sees its noindex | Pick one |
| Sitemap line | Absolute address that returns 200 | Missing, relative or 404 | Add it |
| Size | Under 500 KiB | Longer. Crawlers may ignore the rest | Trim it |
| Vendor names | Match the vendor pages today | Only retired names are listed, such as Anthropic-AI or Claude-Web | Update from `references/agents.md` |

## Step 2. Sort the agents and set the policy

Every agent does one of four jobs. The table of names is in `references/agents.md`.

| Job | What a block costs | Default on public marketing content |
|---|---|---|
| Search index for answers | The engine cannot find or cite the page | Allow |
| Fetch because a person asked | The assistant cannot open a page its user names | Allow |
| Model training | The content stays out of future training runs. Live citations are not affected | Owner's choice |
| Control token (`Google-Extended`, `Applebot-Extended`) | No separate crawler exists. The token limits how content already fetched is used | Owner's choice |

**Decide the training policy**

| Condition | Recommend |
|---|---|
| The business sells what it does, and the content is marketing | Allow training. Being known to the model helps when no search runs |
| The content is the product (journalism, courses, paid data) | Block training, allow search, take legal advice on licensing |
| The owner has no view | Leave it as it is today, record "undecided" and move on |
| The owner wants out of training but still wants citations | Block the training agents and tokens, allow search and user agents |

Two facts to say out loud. robots.txt is a request, not a lock. Some vendors state that fetches made because a person asked may not follow it, so a real lock needs the firewall or a login.

## Step 3. Test the edge

```
python "${CLAUDE_SKILL_DIR}/scripts/edge_check.py" https://<domain>/<key page>/ --must "<a sentence from the answer>"
```

Run it on two or three key pages. The page's own answer sentence goes in `--must`, so a polite 200 that hides a challenge page still fails.

| What came back | Meaning | Do this |
|---|---|---|
| 200 with the key text for every agent | The user agent rule is open | Pass, with the IP caveat below |
| 401 or 403 for AI agents only | A bot rule refuses them | Find the rule in the firewall log, then draft an allow entry |
| 429 on the first request | Rate rule set too tight for bots | Raise the limit for verified agents |
| 200 with a challenge page | Soft block | Same as 403. Challenge pages never get cited |
| 200 with far less text than the browser got | Different content by agent, or a consent wall | Compare the two bodies and remove the difference |
| 301 or 302 to a country or language page | Location routing | Crawlers often come from the United States. Make sure that route still reaches the answer |
| 5xx or a timeout | Server strain or a slow render | Fix speed first. Fetchers acting for a waiting person give up early |
| All agents fail, the browser passes | A blanket "block AI bots" switch | Look for it in the CDN dashboard |

**The IP caveat.** Your request copies the agent's name, not its address. A careful firewall refuses a fake GPTBot and admits the real one. So a fail means "confirm in the log", not "blocked". Vendors publish IP lists or support reverse DNS, listed in `references/agents.md`.

If you cannot send requests, give the person the command, and write "not checked".

## Step 4. Check what the agent receives

Most AI fetchers read the HTML the server sends and do not run scripts. Save the raw response with `curl`, save the page after scripts from the browser's inspector, and compare.

```
python "${CLAUDE_SKILL_DIR}/../aeo-audit/scripts/page_facts.py" raw.html rendered.html --against
```

- The title, H1 and opening answer are in the raw HTML. If not, this is a critical fault.
- Every H2 and the text under it are in the raw HTML. The script lists the ones that are not.
- Prices, spec tables and FAQ answers are in the raw HTML. These are the parts most often loaded later.
- Links to other pages are real `<a href>` links, not click handlers.
- The main content comes early. A page with thousands of lines of menu before the answer risks being cut off by a fetcher with a size limit.
- Raw text share is ideally above 90 percent of the rendered text. Between 50 and 90 percent, read what is missing. Below 50 percent, treat the page as invisible to most AI fetchers.

**Fixes, quickest first.** Turn on the prerender or static export option the framework already has. Print the main answer in the template and let scripts add only the extras. Move FAQ and price data from a widget into the page. Move the key pages to server rendering.

## Step 5. Check the page level controls

Look in the HTML head, the HTTP headers and the element attributes. Headers are the place most people miss.

| Control | Where | Effect | Verdict on a page meant to be cited |
|---|---|---|---|
| `noindex` | Meta robots or `X-Robots-Tag` | Out of the index and the AI features built on it | Critical fault |
| `nosnippet` | Same | Google may not show or quote the text, in AI Overviews and AI Mode too | Critical fault |
| `max-snippet:0` | Same | Same as `nosnippet` | Critical fault |
| `max-snippet` with a small number | Same | Caps the text that can be used | Remove, or raise it |
| `data-nosnippet` | On an element | That element cannot be quoted | Fault when it wraps the answer |
| `noarchive` or `nocache` | Meta robots, read by Bing | Bing said in September 2023 that these limit how Copilot may use a page | Remove unless chosen on purpose |
| Canonical to another page | Head | Credit goes to the other address | Fault when the target lacks the answer |
| Login, paywall or age gate | Page | The fetcher sees the gate | Put a complete short answer outside it |
| Consent wall that replaces content | Page | Same | Overlay the page, never replace it |

## Step 6. Check the indexes

- **Google.** Inspect each key page in Search Console. Looked for "URL is on Google" and the right canonical. A page Google crawled and left out has a quality or duplication problem, not an access one.
- **Bing.** Verify the site in Bing Webmaster Tools, submit the sitemap and inspect the same pages. Several assistants build on Bing, and many owners have never opened it.
- **No access.** Search `site:<domain> <title words>` in both. Seeing the page is good evidence. Not seeing it proves little, so write "unclear".
- **Sitemap.** Lists every page meant to be cited, only 200 and canonical addresses, with a `lastmod` that changes only when the content does.
- **New pages.** Bing accepts instant notices through IndexNow. Google does not use it for normal pages, so use the sitemap and inspection there.

## Step 7. Look in the hidden places

- The CDN dashboard's AI bot switch, managed robots.txt feature and country rules.
- Security plugins that add rules nobody remembers choosing.
- `X-Robots-Tag` set in server config, often left from staging, and often on PDFs.
- A different robots.txt on `www`, the bare domain, `http` and each subdomain.
- Hotlink or referrer rules that break a fetch with no referrer.
- PDF only content. Price lists and spec sheets need an HTML twin.
- Text inside images, which is not reliably read.
- `Content-Signal` lines or licence files added by a CDN. They state preferences, so make sure they say what the owner wants.

llms.txt is not on this list. It opens and blocks nothing, and it is never the fix for a citation problem. When the person wants one, use `llms-txt`.

## Step 8. Give the verdict

One gate per link in the chain. A gate that was not tested is "not checked", never "pass".

| Gate | Pass | Critical | Points |
|---|---|---|---|
| Robots | Every search and user agent allowed on every key page | Any search agent blocked on a key page | 6 |
| Edge | Key text returned to every agent, or the log shows real agents getting 200 | Confirmed refusals or challenge pages | 6 |
| Raw HTML | Answer, headings and FAQ present without scripts | Answer missing | 4 |
| Quoting allowed | No blocking control on key pages | `noindex` or `nosnippet` on a key page | 2 |
| Indexes | Key pages in Google and in Bing | Missing from either | 2 |

The total out of 20 is the access score in `aeo-audit`. Half points are allowed for a gate that passes on some key pages only. Any critical result makes the verdict "blocked" whatever the total says. An unchecked gate scores nothing and is left out of the maximum, so report "11 of 14, edge not checked".

## Fix order

1. **Minutes.** Correct robots.txt, turn off a CDN switch, add the sitemap line, remove a stray meta tag.
2. **Hours.** Firewall allow entry for verified agents, header clean up, Bing verification, sitemap repair.
3. **Days.** Move answers out of widgets, HTML twins for PDFs, consent wall behaviour.
4. **Weeks.** Server rendering for key templates.
5. **Needs approval.** Training policy, opening a blocked section, any change on a shared firewall.

## Ask only when it changes the work

- "Do you want AI companies to train on this content?" Recommend leaving today's setting. Assume undecided.
- "Who manages the firewall or CDN?" Needed only when the edge fails. Otherwise skip it.
- "Is this section blocked on purpose?" Assume yes until answered, and list it as open.

## Done when

- Every key page has a verdict on all five gates, or a "not checked" with the reason.
- The new robots.txt was run through the parser again on the same pages, and the search agents show as allowed.
- After the person applies the change, the live file is fetched again, because a CDN can keep the old one for hours.
- The edge test was repeated after the firewall change.

## Write up

**Verdict line.** One sentence such as "ChatGPT and Perplexity cannot read your blog, because one wildcard rule blocks it".

**Agent table (data)**

| Agent | Purpose | robots.txt | Edge test | Raw HTML | Action |
|---|---|---|---|---|---|

**Findings (short bullets, worst first).** Each has the exact line, header or element, the address where it sits, what it costs, and the fix. Say each thing once.

**The robots.txt to paste,** in a code block, with one line on what changed.

**Action list (data)**

| No. | Fix | Who | Effort | Expected effect | Needs approval |
|---|---|---|---|---|---|

**Still open.** Everything not checked, with the command or screen the person needs.

## Illustration

*A made up situation on a public format, for a shop the size of IKEA. It is not a finding about IKEA.*

The file says this.

```
User-agent: GPTBot
Disallow: /

User-agent: *
Disallow: /*?
Disallow: /p
```

- GPTBot is out of training. Citations in ChatGPT search are unaffected by that line, because OAI-SearchBot does that job.
- `Disallow: /p` was meant for `/print/`. It also blocks `/products/` and `/planning/` for every agent without its own group, OAI-SearchBot and PerplexityBot included. That is the critical finding.
- `Disallow: /*?` keeps filter pages out, which is right, and any product variant that uses a question mark, which may not be.
- Fix. Change `/p` to `/print/`, name the search agents in their own group, repeat the private paths there, then run the parser again on one product page.

## Field notes

- Git Bash on Windows rewrites a bare `/blog/` argument into a Windows folder path, and a robots test then passes by accident. Pass full page addresses. The parser also undoes the rewrite.
- A robots.txt with two groups for the same agent is legal. Crawlers should merge them, and people reading by eye miss the second one.
- An empty `Disallow:` line means allow everything. It is not a mistake.
- robots.txt paths are case sensitive. Agent names are not.
- A page can be cited from a search index even when the live fetch fails, so one citation does not prove access is fine.
- Fetch tools inside assistants cut long pages. An answer near the end of a very long page may never be seen, which is another reason to answer early.

## Hand-offs

- Any critical gate goes to the developer first. Pause content work on those pages.
- All gates pass and the brand is still absent. Run `ai-visibility-baseline`, then `aeo-audit`.
- Missing from one engine only. Run `ai-engine-playbook` with the agent table.
- The person wants an llms.txt. Run `llms-txt`.
