---
name: ai-crawler-access
description: Check and fix whether AI answer engines can actually fetch, read and cite a site, covering robots.txt rules for AI crawlers, search bots versus training bots, CDN and firewall blocks, JavaScript rendering, noindex and snippet controls, and Bing plus Google indexing. Use when asked if ChatGPT, Perplexity, Claude, Copilot, Gemini or Google AI Overviews can see a site, why a site never gets cited, how to block AI training but stay citable, or what to put in robots.txt for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot or Google-Extended.
metadata:
  version: 2.0.0
---

# AI crawler access

An engine that searches cannot link to a page it may not fetch or index. OpenAI, Anthropic and Google each say so on their own help pages, listed in `references/agents.md`. This is gate zero, so it runs before any content work and its result goes first in every report. The check follows one request from the crawler to the quote. Is the agent allowed, does the edge let it in, does the HTML hold the answer, may the text be quoted, and is the page in the index the engine reads.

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

| No. | Check | Good | Fault | Fix |
|---|---|---|---|---|
| R1 | File loads | Status 200, plain text | HTML, a challenge page or a login page comes back | Serve a real text file at the root |
| R2 | Server errors | None | A 5xx on robots.txt. RFC 9309 tells crawlers to treat the whole site as blocked. Google stops crawling for the first 12 hours, then works from its last good copy for up to 30 days | Fix the server error before anything else |
| R3 | One file per host | Each subdomain has its own | Rules on `www` assumed to cover `docs` or `blog` | Check every host that holds answers |
| R4 | Search and user agents | Allowed on every key page | Named and blocked, or caught by `*` | Give them their own allowed group |
| R5 | Groups that name an agent | Repeat the private paths | The agent's own group forgets `/admin/`, because a named group replaces `*` | Repeat every private path in that group |
| R6 | Training agents | A deliberate choice, written down | Nobody knows why they are blocked or allowed | Ask, then record the reason |
| R7 | Assets | CSS, JavaScript and images fetchable | Theme or asset folder blocked | Allow the folder |
| R8 | Wildcards | Cover only junk addresses | `/*?`, `/*.html` or a short prefix such as `/p` that also catches real pages | Lengthen the pattern and test it |
| R9 | Blocked and noindexed together | Never both | A crawler that may not fetch the page never sees its noindex | Pick one |
| R10 | Sitemap line | Absolute address that returns 200 | Missing, relative or 404 | Add it |
| R11 | Size | Under 500 KiB | Longer. Crawlers may ignore the rest | Trim it |
| R12 | Vendor names | Match the vendor pages today | Only names the vendor's page no longer lists, such as Anthropic-AI or Claude-Web | Update from `references/agents.md` |

Lines R13 to R23 in `references/deep-checks.md` cover what the file alone does not show, such as a different file for different visitors. Run them when the site has a CDN, a security plugin, several languages or several hosts.

**When two rules seem to clash**

| Situation | What a crawler that follows RFC 9309 does |
|---|---|
| The agent has its own group and there is a `*` group | It reads only its own group |
| Two groups name the same agent | It joins them |
| `Allow` and `Disallow` both match | The longer path wins. On a tie, Allow wins |
| No rule matches | The page is allowed |
| The file returns 404 | Everything is allowed |

## Step 2. Sort the agents and set the policy

Every agent does one of four jobs. The table of names is in `references/agents.md`.

| Job | What a block costs | Default on public marketing content |
|---|---|---|
| Search index for answers | The vendor says the page will not show, or may show less, in its search answers | Allow |
| Fetch because a person asked | The assistant cannot open a page its user names | Allow |
| Model training | The content stays out of future training runs. OpenAI and Anthropic run separate agents for search, each with its own setting | Owner's choice |
| Control token (`Google-Extended`, `Applebot-Extended`) | No separate crawler exists. The token limits how content already fetched is used | Owner's choice |

**Decide the training policy**

| Condition | Recommend |
|---|---|
| The business sells what it does, and the content is marketing | Allow training. A model can only know the brand without a search if it learned about it, though no vendor promises that it will |
| The content is the product (journalism, courses, paid data) | Block training, allow search, take legal advice on licensing |
| The owner has no view | Leave it as it is today, record "undecided" and move on |
| The owner wants out of training but still wants citations | Block the training agents and tokens, allow search and user agents |

Two facts to say out loud. robots.txt is a request, not a lock. OpenAI, Perplexity, Amazon and Meta state that fetches made because a person asked may not follow it, so a real lock needs the firewall or a login.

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
| 200 with a challenge page | Soft block | Same as 403. The agent reads the challenge and not your page |
| 200 with far less text than the browser got | Different content by agent, or a consent wall | Compare the two bodies and remove the difference |
| 301 or 302 to a country or language page | Location routing | Look up in the log where the crawler's addresses are. Make sure that route still reaches the answer |
| 5xx or a timeout | Server strain or a slow render | Fix speed first. A fetch made while a person waits has little time, though vendors do not publish the limit |
| All agents fail, the browser passes | A blanket "block AI bots" switch | Look for it in the CDN dashboard |

**The IP caveat.** Your request copies the agent's name, not its address. A careful firewall refuses a fake GPTBot and admits the real one. So a fail means "confirm in the log", not "blocked". Vendors publish IP lists or support reverse DNS, listed in `references/agents.md`.

**When it fails, find the door.** A request passes the CDN, the host firewall, the security plugin and the web server, and each can refuse. Lines D1 to D12 in `references/deep-checks.md` take them one at a time. Do not stop at the first one you find, because two layers often hold the same block.

**When it passes, test the odd cases.** One page in a second language, one PDF, one page on the help centre host and one address with a parameter that opens a real product.

If you cannot send requests, give the person the command, and write "not checked".

## Step 4. Check what the agent receives

Do not count on scripts being run. Anthropic says its web fetch tool does not support pages rendered with JavaScript, Google does render pages, Apple says Applebot may, and the other vendors we checked do not say. So the raw HTML is the safe test. Save the raw response with `curl`, save the page after scripts from the browser's inspector, and compare.

```
python "${CLAUDE_SKILL_DIR}/../aeo-audit/scripts/page_facts.py" raw.html rendered.html --against
```

| No. | Check in the raw HTML | Fault | Fix |
|---|---|---|---|
| H1 | Title, H1 and opening answer are there | Missing. This is critical | Print them in the template |
| H2 | Every H2 and the text under it are there. The script lists the ones that are not | Sections load later | Render them on the server |
| H3 | Prices, spec tables and FAQ answers are there. These are the parts most often loaded later | Widget or app adds them | Move the data into the page |
| H4 | Links to other pages are real `<a href>` links | Click handlers | Use links |
| H5 | The main content comes early | Thousands of lines of menu before the answer, so a fetcher with a size limit may cut it off. Googlebot reads the first 2 MB of an HTML file | Move the menu markup after the content, or trim it |
| H6 | Raw text share is ideally above 90 percent of the rendered text | Between 50 and 90, read what is missing. Below 50, treat the page as unreadable for any fetcher that skips scripts. The two figures are our starting values, so change them to fit | Start with the part that holds the answer |

Lines H7 to H16 in `references/deep-checks.md` go through the usual fault for each way of building a site. Run the ones that fit.

**Fixes, quickest first.** Turn on the prerender or static export option the framework already has. Print the main answer in the template and let scripts add only the extras. Move FAQ and price data from a widget into the page. Move the key pages to server rendering.

## Step 5. Check the page level controls

Look in the HTML head, the HTTP headers and the element attributes. Headers are the place most people miss.

| No. | Control | Where | Effect | Verdict on a page meant to be cited |
|---|---|---|---|---|
| Q1 | `noindex` | Meta robots or `X-Robots-Tag` | Out of the index and the AI features built on it | Critical fault |
| Q2 | `nosnippet` | Same | Google may not show or quote the text, in AI Overviews and AI Mode too | Critical fault |
| Q3 | `max-snippet:0` | Same | Same as `nosnippet` | Critical fault |
| Q4 | `max-snippet` with a small number | Same | Caps the text that can be used | Remove, or raise it |
| Q5 | `data-nosnippet` | On an element | That element cannot be quoted | Fault when it wraps the answer |
| Q6 | `noarchive`, `nocache`, `ai-grounding` or `ai-training` | Meta robots or `X-Robots-Tag`, read by Bing | They limit how Microsoft may use a page in AI answers and training. The first two are being replaced, see below | Remove a limit on grounding unless chosen on purpose |
| Q7 | Canonical to another page | Head | Credit goes to the other address | Fault when the target lacks the answer |
| Q8 | Login, paywall or age gate | Page | The fetcher sees the gate | Put a complete short answer outside it |
| Q9 | Consent wall that replaces content | Page | Same | Overlay the page, never replace it |

**Two controls that changed in 2026**

- **Google.** Search Console has a site setting under Settings, Search generative AI. It includes or excludes the site in AI Overviews, AI Mode and the generative features in Discover, and Google says it is not a ranking signal for the rest of Search. The default is included. Check it on every audit, because one click there removes the whole site from those features.
- **Microsoft.** Bing announced in October 2026 that separate AI training and AI grounding preferences replace `noarchive` and `nocache`. The new ones are read from 1 February 2027, and the old two stop counting after 1 March 2027. Grounding is set per page, for example `<meta name="Bingbot" content="ai-grounding:disallow">`, and it allows when nothing is set. An owner who relied on the old tags has to act before that date. Sources are in `references/agents.md`.

## Step 6. Check the indexes

- **I1. Google.** Inspect each key page in Search Console. Look for "URL is on Google" and the right canonical. A page Google crawled and left out has a quality or duplication problem, not an access one.
- **I2. Bing.** Verify the site in Bing Webmaster Tools, submit the sitemap and inspect the same pages. Microsoft says Copilot sends its web searches to Bing, and OpenAI says ChatGPT search for Enterprise and Edu may send queries there. Many owners have never opened it.
- **I3. No access.** Search `site:<domain> <title words>` in both. Seeing the page is good evidence. Not seeing it proves little, so write "unclear".
- **I4. Sitemap.** Lists every page meant to be cited, only 200 and canonical addresses, with a `lastmod` that changes only when the content does.
- **I5. New pages.** Bing accepts instant notices through IndexNow. Google is not on the list of engines that take part, so use the sitemap and inspection there.

What each index status means and what to do about it is in the last section of `references/deep-checks.md`, with lines I6 to I10.

Where a control comes from matters as much as finding it. Lines Q10 to Q17 in `references/deep-checks.md` name the usual sources, so the fix goes in at the source and stays fixed.

## Step 7. Look in the hidden places

- The CDN dashboard's AI bot switch, managed robots.txt feature and country rules.
- Security plugins that add rules nobody remembers choosing.
- The Search generative AI setting in Search Console, on the property and on its parent.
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

**From the gates to a sentence the owner understands**

| Result | Say |
|---|---|
| Robots fails | "Your own rules tell these assistants to stay away" |
| Edge fails | "Your rules invite them and your firewall turns them back" |
| Raw HTML fails | "They get in and find an empty page" |
| Quoting fails | "They can read the page and are told not to repeat it" |
| Indexes fail | "Nothing blocks them, and the page is missing from an index that some of them search" |
| All pass | "Access is not the reason. Look at the answers and at the brand" |

## Fix order

The commands, the message to the firewall administrator and the way back for each change are in `references/fix-recipes.md`.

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

*Birch and Beam, an invented furniture shop with a large catalogue.*

The file says this.

```
User-agent: GPTBot
Disallow: /

User-agent: *
Disallow: /*?
Disallow: /p
```

- GPTBot is out of training. That line does not decide whether the shop can show in ChatGPT search, because OpenAI uses OAI-SearchBot for that and says each setting is independent.
- `Disallow: /p` was meant for `/print/`. It also blocks `/products/` and `/planning/` for every agent without its own group, OAI-SearchBot and PerplexityBot included. That is the critical finding.
- `Disallow: /*?` keeps filter pages out, which is right, and any product variant that uses a question mark, which may not be.
- Fix. Change `/p` to `/print/`, name the search agents in their own group, repeat the private paths there, then run the parser again on one product page.

## Field notes

- Git Bash on Windows rewrites a bare `/blog/` argument into a Windows folder path, and a robots test then passes by accident. Pass full page addresses. The parser also undoes the rewrite.
- A robots.txt with two groups for the same agent is legal. Crawlers should merge them, and people reading by eye miss the second one.
- An empty `Disallow:` line means allow everything. It is not a mistake.
- robots.txt paths are case sensitive. Agent names are not.
- A page can be cited from a search index even when the live fetch fails, so one citation does not prove access is fine.
- Fetch tools can cut long pages. Anthropic documents a length limit that developers can set on its web fetch tool, and most vendors say nothing. An answer near the end of a very long page may never be seen, which is another reason to answer early.

## Hand-offs

- Any critical gate goes to the developer first. Pause content work on those pages.
- All gates pass and the brand is still absent. Run `ai-visibility-baseline`, then `aeo-audit`.
- Missing from one engine only. Run `ai-engine-playbook` with the agent table.
- The person wants an llms.txt. Run `llms-txt`.
