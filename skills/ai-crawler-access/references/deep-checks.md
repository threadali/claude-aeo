# Deep checks per gate

The numbering follows on from the tables in `SKILL.md`. Mark each line pass, fault, not applicable or not checked. Vendor screens and settings move, so where a line names a platform, find the setting by its purpose when the label has changed.

## Gate 1. Robots, beyond the file itself

| No. | Check | Fault | Fix |
|---|---|---|---|
| R13 | One robots.txt is served whoever asks | A CDN or security plugin adds lines for some agents or some countries | Fetch it with a browser name and an AI agent name, compare the two |
| R14 | The served file equals the file the owner edits | The plugin writes a virtual file and a real file on disk wins, or the reverse | Find which one is served and delete the other from the process, with a yes |
| R15 | No byte order mark or hidden character before the first line | A strict parser may ignore the first group. Google skips the mark | Save as plain UTF-8 without a mark |
| R16 | Every group has at least one rule under its agent lines | An agent line with no rule, which a parser may join to the group below it | Add the rule, or remove the group |
| R17 | Spelling of agent names | "GPT-Bot", "Claudebot-Search" and other names nobody uses | Copy from `agents.md` |
| R18 | `Allow` lines that rescue pages inside a blocked folder still match real addresses | The folder was renamed and the Allow was not | Update, then test one page |
| R19 | Rules use the address people and sitemaps use | Rule written for `/Blog/` and the site uses `/blog/` | Match the case |
| R20 | Encoded and non English addresses are covered as they are served | A rule in plain letters, addresses in percent encoding | Test one such page with the parser |
| R21 | Language folders follow the same policy | `/de/` and `/fr/` missed when the rule was written | Test one page per language |
| R22 | Lines such as `Crawl-delay` or `Noindex` are not relied on | The owner believes they work everywhere | Explain that support differs. Anthropic reads `Crawl-delay`, Google and Amazon do not. Use a real control |
| R23 | A temporary block has an end date and an owner | "Blocked during the redesign", two years ago | Ask, then remove |

## Gate 2. The edge, layer by layer

A request passes several doors, and any of them can refuse. Ask about each by name, because the person who answers for one often does not know about the next.

| No. | Door | Look for | Fix |
|---|---|---|---|
| D1 | CDN bot settings | A switch that blocks AI bots as a group, or a "definitely automated" rule set to block | Turn it to allow for verified search and user agents |
| D2 | CDN custom rules | A rule that matches "bot", "crawler" or "GPT" in the name | Narrow it to the agents the owner means |
| D3 | Rule order | An allow entry that sits under a block | Move it up |
| D4 | Country rules | Only home country visitors allowed | Exempt verified agents |
| D5 | Rate limits | A limit per address that a crawler passes in a minute | Raise it for verified agents |
| D6 | Host firewall | A shared host that refuses unknown bots, with no screen for the owner | Ask the host in writing, and quote the time and status of one refusal |
| D7 | Security plugin or app | A "bad bot" list that was accepted at install | Read the list, remove the search and user agents |
| D8 | Web server config | A user agent block copied from a blog post years ago | Remove the names, reload, test |
| D9 | Under attack or waiting room mode | Left on after an incident | Turn off, set a reminder next time |
| D10 | Cache | A challenge page or an error page stored and served to all | Purge, then exclude those from the cache |
| D11 | Certificates and old protocols | A certificate chain that a browser repairs and a simple client does not | Install the full chain, test with `curl` and no `-k` |
| D12 | Consent tool | Replaces the page until a choice is made | Let the text load behind the banner |

**Which door refused.** The reply headers usually say. Look at `server`, any header with the CDN's name, and the wording of the error page. A refusal with the host's own error page came from the host. One with a request id and the CDN's design came from the CDN.

## Gate 3. Raw HTML by the way the site is built

| No. | Kind of site | Check | Usual fault | Fix, smallest first |
|---|---|---|---|---|
| H7 | Classic CMS with a page builder | Tabs, counters and price tables are in the source | The widget fetches its text after load | Swap the widget for plain text or an HTML table |
| H8 | Single page app | View source shows more than one empty `div` | Everything arrives by script | Prerender the public pages, then move them to server rendering |
| H9 | Framework with server rendering | The page data is in visible elements and not only in a script block | The text sits in a JSON blob until the script runs | Render the component on the server |
| H10 | Hosted shop | Reviews, stock and variant prices | Apps add them by script | Ask the app for server output, or print a summary in the template |
| H11 | Headless CMS | The preview and the live site agree | New text waits for a rebuild | Rebuild on publish |
| H12 | Docs generator | Version pickers and code tabs | Only the first tab is in the source | Print all tabs, hide with CSS |
| H13 | Embedded third party help widget | Answers live in a frame from another host | They count for that host, or for nobody | Copy the main answers into your own page |
| H14 | Any | Lazy loaded sections | Text requested on scroll | Load text at once, delay only images |
| H15 | Any | Text drawn by CSS or in a canvas | Not in the source as text | Use real text |
| H16 | Any | The document is well formed around the main text | An unclosed comment, `noscript` or `template` tag swallows the content for simple parsers | Validate, close the tag |

**Find the answer sentence in one line.** Replace the words and the address.

```
curl -sL https://<domain>/<page>/ | grep -c "words from the answer"
```

Zero means the words are not in the source as you typed them. Check for a typographic apostrophe or a tag in the middle of the phrase before you call it a fault. Choose four or five plain words with no punctuation.

## Gate 4. Quoting controls, where they come from

| No. | Source | Look | Fix |
|---|---|---|---|
| Q10 | CMS wide switch that discourages search engines | Site settings | Turn off on a live site |
| Q11 | SEO plugin defaults per content type | A whole type set to `noindex`, such as posts or products | Change the default, then check pages with their own setting |
| Q12 | Header sent by the server for a file type | `curl -sI` on one PDF and one page | Remove from the server config |
| Q13 | Two robots tags on one page | Theme and plugin each print one. Google applies the more restrictive rule | Remove the extra one |
| Q14 | Tag added by a script | Raw and rendered source differ | Print one tag on the server |
| Q15 | `data-nosnippet` on a wrapper | The whole article sits inside | Move it to the part it was meant for |
| Q16 | Canonical changed by a script or by a filter | Raw and rendered canonical differ | One canonical, on the server |
| Q17 | Pages in the index only through a parameter address | The clean address says "duplicate" | Link and canonical to the clean one |

## Gate 5. Index checks after the first answer

| Report says | Meaning | Do |
|---|---|---|
| Discovered, not crawled | Known and not fetched | Link to it from a strong page, check server speed |
| Crawled, not indexed | Read and left out | Compare with the pages that rank. Merge or add what is missing |
| Duplicate, another canonical chosen | The engine prefers a different address | Decide which one is right, then align links, sitemap and canonical |
| Excluded by noindex | A control from gate 4 | Remove, then ask for a recrawl |
| Blocked by robots.txt | Gate 1 | Fix there first |
| Soft 404 | The page looks empty or missing | Often an empty shell. Go to gate 3 |
| Indexed, with old text | Not recrawled since the change | Ask for a recrawl, check `lastmod` |

| No. | Check | Fault | Fix |
|---|---|---|---|
| I6 | Bing shows the current title and description | A version from last year | Submit the address |
| I7 | The sitemap index lists every child sitemap, and each loads | A child returns 404 after a plugin change | Regenerate, resubmit |
| I8 | Key pages are within a few clicks of the home page | Only reachable through search or filters | Add a hub link |
| I9 | Moved pages redirect in one step | Three hops through old addresses | Point each old address at the final one |
| I10 | The brand's own subdomains are verified too | Docs and blog never added to webmaster tools | Add each, submit each sitemap |
