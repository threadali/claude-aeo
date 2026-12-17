# Illustrative example. A first AEO review of a public open source site

Run on 16 December 2026 with the `aeo-account-lead` agent from this plugin. It read five public pages one at a time and could not query any AI engine, so every AI answer is marked not checked. The site is a well known open source project chosen as a neutral public example. It is not a client and the project did not ask for this review. The output below is unedited apart from one closing line about the test machine's setup, which was removed.

The prompt asked for crawler access, a page answer score for two or three pages, entity consistency, ten questions with draft waves, the top five fixes and one answer first outline, in under 1,800 words.

---

# First AEO review: curl.se (16 Dec 2026)

**Conclusion:** AI crawlers are allowed in. The pages are trustworthy and well anchored, so the content is strong. The weakness is the format. The two biggest pages (the man page and the FAQ) are very long single pages. My own fetch of the man page stopped at about a third of the text. The tutorial has no opening answer, no date and some stale examples. AI answers were not checked: no engine was queried.

**Brief as I read it (five lines):**
- **Brand and site:** curl.se, the home of the open source curl project. It is not a client.
- **What it offers and to whom:** a free command line tool and library (libcurl) for moving data with URLs, for developers.
- **Goal:** when developers ask ChatGPT, Perplexity or Google AI how to do something with curl, the answer comes from curl.se and cites it.
- **Data:** public pages only. No engine queries, no analytics, no Search Console.
- **Scope:** a first review in one pass. Defaults I chose: I did it myself with no specialist agents, because it was five sequential reads. I read robots.txt, the home page, /docs/tutorial.html, /docs/faq.html and /docs/manpage.html, one at a time. I filled in no forms and wrote no files.

---

## 1. AI crawler access (robots.txt)

The whole file:
```
User-agent: *
Disallow: /dev/log.cgi
```

| Check | Result |
|---|---|
| GPTBot, OAI-SearchBot, ChatGPT-User | **Allowed.** None is named, so the `*` rule applies. |
| ClaudeBot, PerplexityBot, Google-Extended, CCBot, Applebot-Extended, Bytespider | **Allowed**, for the same reason. |
| Blocked paths | Only `/dev/log.cgi`. |
| Sitemap line | **None** in robots.txt. |
| Pages load as server HTML without scripts | **Yes** for the 4 pages I fetched, using my fetch tool's user agent only. |

**Not checked:**
- Whether a server, CDN or firewall blocks or rate-limits particular AI user agents.
- Meta robots tags and X-Robots-Tag headers.
- Whether /sitemap.xml or /llms.txt exist.
- Response codes when the request uses each AI bot's user agent.
- Whether Bing indexes the site, which matters because ChatGPT search draws on Bing.

## 2. Page answer checklist (three pages)

Scoring: pass = 1, partial = 0.5. The score is out of the items I could check. My fetch tool does not show the `<head>`, so structured data (JSON-LD) is **not checked** on every page.

| Item | Tutorial | FAQ | Man page |
|---|---|---|---|
| A. Direct answer in the first 50 words | Fail | Partial | Pass |
| B. Headings match how people ask | Fail | Pass | Partial |
| C. Each section stands alone with its own anchor | Not checked | Pass | Pass |
| D. Command example near the top of each section | Partial | Does not apply | Pass (only the part I read) |
| E. Visible freshness (version or date) | Fail | Fail | Partial |
| F. Named owner or author visible | Fail | Pass | Not checked |
| G. No stale or broken content found | Fail | Fail | Partial |
| H. Structured data | Not checked | Not checked | Not checked |
| **Score** | **0.5 / 6** | **3.5 / 6** | **4.5 / 6** |

**Tutorial (/docs/tutorial.html), about 4,000 words. Failing items:**
- **A:** It opens straight into "Simple Usage". Nothing says what curl is or what the page covers.
- **B:** About 35 headings, all topic labels such as "Referrer", "Netrc" and "Ranges". None is a question, and few are tasks.
- **D:** About 12 of the ~35 sections start with prose or sample output instead of a command.
- **E and F:** No date, no curl version, no author.
- **G (these come from my fetch tool's report; please confirm on the page):**
  - `--tlv1.0`, which looks like a typo for `--tlsv1.0`. TLS 1.0 is obsolete anyway.
  - User-agent examples for Netscape and MSIE 4.01.
  - kerberos4 and LDAP v2 mentions.
  - An apt key written to `trusted.gpg.d`.
  - "Authentication support is still missing" in the DICT section.
  - "fool or trick stupid servers" in the wording.

**FAQ (/docs/faq.html), about 5,000 words. Failing items:**
- **A:** The first answer is "curl is the name of the project." That is not a definition.
- Of about 93 headings, roughly 76 are full questions. The other 17 are statements such as "I found a bug".
- Many answers open with background before the actual answer.
- **E:** No updated date. The newest time markers are in the text ("In December 2025…").
- **G:** Stale references, including "Since curl 7.53.0", RFC 2616 (now replaced), and a still-unconfirmed ECCN answer.

**Man page (/docs/manpage.html). Failing items:**
- **Size:** about 301,000 characters on one page. My fetch read only the first 100,000. An AI fetcher with a similar limit **would not see options that come late in the alphabet.** This is the most concrete finding in the review.
- **Version:** the page says "describes curl 8.24.1", but the home page says the latest release is 8.24.0 (2026-12-09). The man page may be built from the development branch. Not verified.
- "Added in" version notes are missing on some options (for example `--basic`) and placed inconsistently on others.
- Every entry repeats the same filler sentence ("Providing … multiple times has no extra effect"), which an engine could quote instead of the real definition.
- Typos: "The is the default", and "eprt" without its dashes.
- My fetch showed backslashes inside option names (`\--data`). These may come from the fetch tool rather than the page: **not checked.**

## 3. Entity consistency (the pages I read)

| Where | How curl describes itself |
|---|---|
| Home page | "command line tool and library for transferring data with URLs". Also "the Internet transfer engine for countless software applications" and "free and open source software". |
| Man page | "a tool for transferring data from or to a server using URLs… powered by libcurl" |
| FAQ | "curl is the name of the project", a play on "Client for URLs". libcurl is "a reliable and portable library for doing Internet data transfers". |
| Tutorial | No self-description. |

**What lines up:**
- The core idea, "transfer data with URLs", is the same everywhere.
- The name is spelled "curl" in lowercase throughout. The FAQ explicitly separates it from CURL the language and from PHP/CURL. That is good for telling entities apart.

**What does not line up:**
- **License:** the home page tooltip says "MIT/X derivate license" ("derivate" looks like a typo); the FAQ says "MIT derivative license… similar but not identical to the MIT license".
- **Founder and leader:** Daniel Stenberg is named only in the FAQ. He is not on the home page.
- **Start year:** only the FAQ gives one: the name has been "in effective use since 1998". No page states when the project was founded.
- **Version:** 8.24.0 on the home page against 8.24.1 on the man page (see above).

**Not checked:** GitHub, Wikipedia, Wikidata, everything.curl.dev (the project's book, which is on a separate domain), and any Organization or SoftwareApplication structured data.

## 4. Ten likely developer questions, with draft waves

**Not graded.** I could not run the engines, so the current AI answers and citations for every question below are not checked. The wave numbers are my draft. They are based on how common the task is and on whether curl.se already has the right content.

| # | Question | Best curl.se source today | Draft wave |
|---|---|---|---|
| 1 | How do I send a POST request with JSON using curl? | Man page `--json` and `-d`; tutorial "POST (HTTP)" | 1 |
| 2 | How do I download a file with curl and keep its name? | Tutorial "Download to a File"; man page `-O` | 1 |
| 3 | How do I make curl follow redirects? | FAQ redirect answer; man page `-L` | 1 |
| 4 | How do I add headers or a bearer token to a curl request? | Man page `-H` and `--oauth2-bearer`; tutorial "Extra Headers" | 1 |
| 5 | How do I see the response headers, or debug a curl request? | Man page `-i`, `-I` and `-v`; tutorial "Verbose / Debug" | 2 |
| 6 | How do I fix "SSL certificate problem" errors in curl? | Man page `-k` and `--cacert`; FAQ. This is a chance for the official, safer answer to replace "just use -k". | 2 |
| 7 | How do I upload a file or send multipart form data with curl? | Man page `-F`; tutorial "Uploading" | 2 |
| 8 | How do I use curl through a proxy? | Tutorial "Proxy"; man page `-x` | 2 |
| 9 | How do I resume or retry a failed download with curl? | Tutorial "Resuming File Transfers"; man page `-C` and `--retry` | 2 |
| 10 | What is the difference between curl and wget? | Not found on the pages I read. Not checked whether curl.se has a comparison page. | 3 |

## 5. Top five fixes, ranked by impact against effort

1. **Split the man page into one page per option, or add a short page for each of the 25 most-asked options.** Each page would have a one-line definition, an example, "added in" and a link back to the full man page. *Impact: high. Effort: medium* (the pages can be generated from the existing man page source). This fixes the truncation problem directly and gives each question its own address to cite.
2. **Rewrite the tutorial as task pages that answer first** (outline below). Fix the stale items in the same pass. *Impact: high. Effort: medium.*
3. **Show a version and date line on the tutorial, FAQ and man page**, generated at build time, for example "Applies to curl 8.24.0, updated 2026-12-09". Settle the 8.24.0 against 8.24.1 question. *Impact: medium-high. Effort: low.*
4. **Use one identity sentence on the home page, FAQ, man page and tutorial.** Name Daniel Stenberg and the license in the same way everywhere. Add SoftwareApplication and Organization structured data with sameAs links (GitHub, Wikidata, Wikipedia). Add a Sitemap line to robots.txt. *Impact: medium. Effort: low.*
5. **Link the top tasks between curl.se and everything.curl.dev in both directions**, so the two official sites point to each other instead of competing for the same citation. *Impact: medium. Effort: medium.* Not checked: how the engines split their citations between the two domains today.

### Answer-first outline: /docs/tutorial.html → "How to use curl: common tasks with examples"

- **Opening (40–60 words):** "curl is a command line tool and library for transferring data with URLs. This page shows the command for each common task, current as of curl 8.24.0." Then a date line and a link to the man page.
- **Task index:** a jump list of the sections below.
- **Each section** is a question heading, then a one-line answer, then the command, then one line on what each flag does, then a link to the man page anchor:
  - How do I download a file and keep its name? (`-O`, `-o`)
  - How do I send a POST request with JSON? (`--json`, `-d`)
  - How do I add headers or a bearer token? (`-H`)
  - How do I follow redirects? (`-L`)
  - How do I see response headers or debug a request? (`-i`, `-I`, `-v`)
  - How do I upload a file or send form data? (`-T`, `-F`)
  - How do I use a proxy? (`-x`)
  - How do I resume or retry a download? (`-C -`, `--retry`)
  - How do I handle certificate errors safely? (`--cacert` first, with a warning about `-k`)
  - How do I send cookies? (`-b`, `-c`)
- **Less common protocols** (DICT, TELNET, LDAP, FTP details) move to a separate page so the main page stays short.
- **Short FAQ at the end:** 5 questions, each answered in one sentence.

---

## Open questions (each with my recommendation)

1. **Should I run the ten questions through ChatGPT, Perplexity and Google AI to get a real baseline?** Recommended: yes, and have the `ai-visibility-analyst` do it as soon as engine access is approved. Until then every wave stays a draft.
2. **Should I also read everything.curl.dev, the GitHub README and the Wikipedia and Wikidata entries for curl?** Recommended: yes. This review only covers curl.se, and those sources may be what the engines quote today.
3. **Is the 8.24.0 against 8.24.1 difference real or a reading error?** Recommended: check the man page source on GitHub before raising it as a fix. It is "seen, not verified".
4. **Since curl is not a client, should this go to the project at all?** Recommended: keep it internal as a worked example. If it is shared, send only fixes 1–3 as a polite GitHub issue, and only after you approve it. Nothing is sent without that approval.


**Sources read:** [robots.txt](https://curl.se/robots.txt) · [home page](https://curl.se/) · [tutorial](https://curl.se/docs/tutorial.html) · [FAQ](https://curl.se/docs/faq.html) · [man page](https://curl.se/docs/manpage.html)
