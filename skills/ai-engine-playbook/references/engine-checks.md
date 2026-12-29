# Checks for each engine

Run the shared lines first, then only the group for the engine asked about. Keep the proof for each fault, and name what you could not check. Agent names, partners and report names were checked on 26 December 2026 against the pages listed in `engines.md`. Open the vendor's page again for any line a decision rests on, and write the date you looked.

What an engine picks once it can see a page is not published in detail. Lines about emphasis are worded as things to try.

## Shared by all engines

| No. | Check | Fault | Fix |
|---|---|---|---|
| E1 | The target page answers 200 to a plain request, with the answer in the raw HTML | Script shell, consent wall, login | `ai-crawler-access` |
| E2 | The question was asked in a new chat, two or three times, with the date and mode noted | One try, or a screenshot sent by a colleague | Ask again under fixed conditions |
| E3 | It is known whether the engine searched | "It does not cite us", when it cited nobody | Turn search on, or ask for sources, and log both ways |
| E4 | The page that should win exists | Three pages share the question, or none has it | Choose one owner page |
| E5 | The page is linked from other pages of the site and is in the sitemap | It is reachable only through the site's search box | Link it from the parent page |
| E6 | The brand's name and category are stated on the page | "We" and "our solution" all the way | Name both in the first section |
| E7 | The question suits the site at all | An informational question where only reference sites appear | Choose a narrower one with `fan-out-map` |

## Google AI Overviews and AI Mode

| No. | Check | Where | Fault | Fix |
|---|---|---|---|---|
| G1 | The exact address is indexed, and Google chose the same canonical | URL inspection | "Crawled, currently not indexed", or another canonical | Fix the reason first |
| G2 | Snippets are allowed, and the site is included | Robots tag, header, `data-nosnippet` in the HTML, and Search Console under Settings, Search generative AI | `nosnippet`, `max-snippet:0`, the answer sits inside a closed off element, or the site is set to exclude | Remove, move the answer out, or ask the owner about the setting |
| G3 | The page has a position for the question or a close one | Search Console, filter by page | No impressions | Ordinary search work before anything else |
| G4 | An overview shows for this query in this country | Search it, logged out, on a phone and a desktop | None shows | Log "no overview". There is nothing to win today |
| G5 | The cited passages are read, not only the domains | Open each source | List of domains with no notes | Copy the sentence each one gave |
| G6 | The sub questions behind the answer are covered | Compare the answer's parts with your headings | The answer has five parts, your page covers two | Add the parts that fit the page, link the rest |
| G7 | AI Mode was tested apart from AI Overviews | Two logs | One result reported for both | Run it again in the other |
| G8 | Clicks are read with care | The generative AI report in Search Console, by page and date. It has no queries | "AI Overviews cost us 30 percent" with no other cause checked | Compare position, impressions and season first |

## Gemini app

| No. | Check | Fault | Fix |
|---|---|---|---|
| M1 | Lines G1 to G3 pass | Any fault | Fix there |
| M2 | The state of Google-Extended is known and chosen | Blocked by a plugin's default list | Ask the owner. It concerns Gemini, not Search |
| M3 | Sources were opened | "Gemini gave no sources" | Look for the sources control under the answer, or ask for links |
| M4 | A link in the answer was tested | The address does not exist | Log it as invented. Redirect it only if many people arrive there |

## ChatGPT search

| No. | Check | Where | Fault | Fix |
|---|---|---|---|---|
| O1 | OAI-SearchBot is allowed by name or by the general group | robots.txt | Blocked together with GPTBot | Separate groups, one decision each |
| O2 | The firewall lets OAI-SearchBot and ChatGPT-User through | Security log | Challenge pages, 403 | Allow by the vendor's published addresses, not by name alone |
| O3 | Key pages are in Bing's index | Bing Webmaster Tools | Missing or an old copy | Submit, fix the reason. OpenAI says it uses search providers and names Bing for Enterprise and Edu. It does not publish how much weight Bing has, so treat this as a check, not a cause |
| O4 | Logs show visits from those agents | Server log | None in 30 days | Go back to O1 and O2 |
| O5 | The brand is described alike on its own site and main profiles | Five largest profiles | Different category or audience | `entity-building` |
| O6 | A shopping or local style answer is noted as its own format | The answer itself | Compared with a text answer | Log it apart |
| O7 | Links are recognised in analytics | `utm_source=chatgpt.com` and the referrer | Visits filed under "other" | `citation-tracking` |

## Perplexity

| No. | Check | Fault | Fix |
|---|---|---|---|
| P1 | PerplexityBot allowed, and Perplexity-User not refused by the firewall | Either refused | Allow both |
| P2 | The page shows a true updated date and current facts | Old year in the title | Correct the facts, then the date |
| P3 | All numbered sources were opened | Only the first noted | Log rank and type of each |
| P4 | Community threads among the sources were read | "Reddit is in there" | Which thread, what it says of you, how old |
| P5 | Focus or source settings were on default | Set to academic or social | Repeat on default |
| P6 | Figures name their source on the page | Bare numbers | Source and year in the sentence |

## Microsoft Copilot

| No. | Check | Fault | Fix |
|---|---|---|---|
| C1 | Site verified in Bing Webmaster Tools, sitemap read without errors | Never opened | The 20 minute routine in `SKILL.md` |
| C2 | Key pages indexed, with the current title | Old address after a move | Redirects, then submit |
| C3 | No grounding limit nobody chose. Look for `noarchive`, `nocache` and `ai-grounding` | One is present | Decide with the owner. The old two stop counting after 1 March 2027 and the new preferences take over |
| C4 | Which Copilot was tested is written down | "Copilot", with no more | The public one, the one in the browser and the one inside work accounts can answer from different sources |
| C5 | The AI performance report was read, where shown | Skipped | Pages cited and grounding queries, copied with the period |
| C6 | IndexNow pings are sent on change | Not set up | Turn on the platform's switch. It tells Bing about a change, it does not promise anything |

## Claude

| No. | Check | Fault | Fix |
|---|---|---|---|
| A1 | Claude-SearchBot and Claude-User allowed | Blocked with ClaudeBot in one group | Separate decisions |
| A2 | Claude searched in the test | No sources, so the answer is from memory. Claude decides for itself when to search | Ask it to search the web, run again, and log both |
| A3 | The page reads well as plain text | Tables built from boxes lose their order | Real headings, lists and tables |
| A4 | The claim, its limit and its source stand together | Source at the foot of the page | Put them in one passage |

## Any other assistant

For Meta AI, Grok, DeepSeek, Mistral, Kagi, a shop's assistant or one that arrives next month, answer these before giving advice.

| No. | Question | Where to look |
|---|---|---|
| X1 | Does it search the web, and does it say with whose index | Vendor help page |
| X2 | Which agent fetches pages, and does it follow robots.txt | Vendor crawler page, then your log |
| X3 | Does it show sources | Ask it five of the buyer's questions |
| X4 | Which referrer do its links carry | Click one and read your own analytics |
| X5 | Do customers use it | Ask the last ten. If nobody does, stop here |
