# Answerable · Claude AEO and GEO Skills and Agents

Claude AEO skills for Claude Code that work on one thing, getting your brand named and your pages cited when people ask ChatGPT, Perplexity, Gemini, Copilot or Google AI Overviews. You get 19 skills and 6 agents for answer engine optimization (AEO) and generative engine optimization (GEO), from the first AI search audit to monthly citation tracking. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 19](https://img.shields.io/badge/skills-19-brightgreen.svg)](#the-19-aeo-and-geo-skills)
[![Agents 6](https://img.shields.io/badge/agents-6-brightgreen.svg)](#the-aeo-agent-team)

**Who it is for.** Business owners, in house marketers, SEO freelancers and agencies whose buyers now ask an AI assistant before they search.

**What you get.**

- An AI search audit that judges access, answers, proof, brand entity and tracking in plain words, with every fix ranked by impact and effort
- A check that AI crawlers such as OAI-SearchBot, GPTBot, ClaudeBot and PerplexityBot can reach and quote your pages
- An AI visibility baseline that shows who the engines cite today and how they describe your brand
- The questions to answer first, graded by how weak the AI answers are right now
- Answer first articles, FAQ blocks, featured snippet answers and fair comparison pages
- Schema markup, entity fixes and a plan to earn the brand mentions AI answers may cite
- A monthly AI visibility report with citations, share of voice and AI referral traffic
- Judgements you can check, because small scripts count the facts, the skill reads the page and every verdict comes with its reason
- No paid AEO tool needed to start, an honest answer on llms.txt, and nothing published without your yes

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/claude-aeo
/plugin install answerable-aeo@answerable-aeo
```

Then just ask. "Can ChatGPT and Perplexity see example.com", "Which questions should we answer first to get cited" or "Write an answer page for how long does a home battery last". Claude picks the right AEO skill by itself.

Already use the [360 Marketing marketplace](https://github.com/threadali/claude-marketing-skills)? Then one line is enough.

```
/plugin install answerable-aeo@360-marketing
```

Prefer plain files? Copy the skills and agents into your Claude folder instead. This works in macOS, Linux and Git Bash on Windows.

```
git clone https://github.com/threadali/claude-aeo
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r claude-aeo/skills/* ~/.claude/skills/
cp claude-aeo/agents/*.md ~/.claude/agents/
```

<details>
<summary>Update or remove</summary>

```
/plugin marketplace update answerable-aeo
/plugin uninstall answerable-aeo@answerable-aeo
```

</details>

## The 19 AEO and GEO skills

The skills follow one method from access to tracking, so the output of one is the input of the next.

```mermaid
flowchart LR
  A[Check] --> B[Plan]
  B --> C[Answer]
  C --> D[Track]
  D --> C
```

### AI search audit and AI visibility skills

| Skill | Ask it to |
|---|---|
| `aeo-audit` | Judge a site's AI answer readiness and rank every fix by impact and effort |
| `ai-crawler-access` | Check that AI assistants can fetch and cite the site, and block AI training without losing answers |
| `ai-visibility-baseline` | Log who AI engines cite and how they describe the brand today |
| `ai-engine-playbook` | Find out why a brand shows in one engine and not another, for ChatGPT, Perplexity, Google AI Overviews, AI Mode, Gemini, Copilot and Claude |
| `llms-txt` | Decide whether llms.txt is worth having and write an honest one when it is |

### Question research and content planning skills

| Skill | Ask it to |
|---|---|
| `question-research` | Find the real questions buyers ask, from support, sales and reviews first |
| `answer-gap-grading` | Rank questions by how weak AI answers are and what proof the business can add |
| `fan-out-map` | Split one question into the sub questions AI engines may search, then plan the headings |

### Answer first content writing skills

| Skill | Ask it to |
|---|---|
| `answer-first-writing` | Write a page where every section answers its own question and is worth quoting |
| `answer-block-rewrite` | Rewrite pages that rank but never get cited, section by section, on the same URL |
| `faq-blocks` | Write short FAQ answers that engines can lift as they are |
| `featured-snippets` | Win a featured snippet or People Also Ask spot by rewriting one section in the right format |
| `information-gain` | Turn the business's own records into citable facts and data studies |
| `comparison-answers` | Build fair versus, alternatives and best for pages with a source behind every claim |

### Schema, entity and brand mention skills

| Skill | Ask it to |
|---|---|
| `aeo-schema` | Link brand, author, article and FAQ markup so machines know who said what |
| `entity-building` | Make the brand one clear, consistent entity everywhere it appears |
| `brand-mentions` | Earn the reviews, press and community mentions that AI answers may cite |
| `ai-answer-correction` | Fix wrong things AI says about the brand at their source |

### AI citation tracking skills

| Skill | Ask it to |
|---|---|
| `citation-tracking` | Report citations, share of voice and AI referral traffic every month |

## The AEO agent team

Talk to the lead. It plans the job, hands each part to a specialist, checks what comes back and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

| Agent | Talk to it when |
|---|---|
| `aeo-account-lead` | A request covers more than one area and you want one plan and one answer |
| `ai-visibility-analyst` | You need an audit, a crawler check, a baseline or a ranked question list |
| `answer-content-writer` | You need answer pages, rewrites, FAQs, snippet answers or comparison pages |
| `entity-builder` | AI describes the brand wrongly, or names competitors and never you |
| `schema-specialist` | You need linked structured data that matches the page |
| `citation-tracker` | You want the monthly report and the reason behind every lost citation |

## A worked example

One request to the `aeo-account-lead` agent on a public open source site, with no analytics, no Search Console and no access to any AI engine. It asked for crawler access, a page score for three pages, entity consistency, ten likely questions, the top five fixes and one answer first outline, in under 1,800 words.

The crawler check it returned, unedited.

| Check | Result |
|---|---|
| GPTBot, OAI-SearchBot, ChatGPT-User | **Allowed.** None is named, so the `*` rule applies. |
| ClaudeBot, PerplexityBot, Google-Extended, CCBot, Applebot-Extended, Bytespider | **Allowed**, for the same reason. |
| Blocked paths | Only `/dev/log.cgi`. |
| Sitemap line | **None** in robots.txt. |
| Pages load as server HTML without scripts | **Yes** for the 4 pages I fetched, using my fetch tool's user agent only. |

The page checks it returned, unedited. This run is from an earlier version that still added up a score. The skills now give the verdict in words.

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

Its strongest finding was one no checklist would catch. The largest reference page was about three times longer than the agent's own fetch could read, so an AI fetcher with a similar limit would never see the entries near the end. It marked every AI answer as not checked because no engine was run. The full output with the fixes and the outline is in [docs/examples/first-aeo-review.md](docs/examples/first-aeo-review.md). The site is a neutral public example, not a client.

## How it behaves

Every skill restates your brief, works from your data, and marks anything it could not check as not checked instead of guessing. It never invents an AI answer it did not see, a statistic or a review. Suggestions stay suggestions until you confirm them. Nothing is published, posted or sent for you, and no skill promises a citation.

## FAQ

### What is answer engine optimization?

Answer engine optimization (AEO) is the work of getting your pages quoted and your brand named when people ask an AI assistant a question. It covers access for AI crawlers, pages that answer in their first lines, proof worth citing, a clear brand entity and mentions on other sites.

### What is the difference between SEO, AEO and GEO?

SEO works on getting a page ranked in search results. AEO works on being the page that answers the question. GEO, short for generative engine optimization, works on being the brand an assistant recommends. Many people use the last two names for the same thing. This repo covers both and reports them apart, because the first depends on your own pages and the second depends more on what others say about you. SEO still comes first, because Google says a page must be indexed to show in its AI features, and OpenAI and Microsoft say their assistants send queries to search services. For that side use [Page One](https://github.com/threadali/claude-seo-skills).

### How do I get my brand mentioned by ChatGPT?

Ask "Why does ChatGPT never mention us" and Claude starts with the audit. It checks that OpenAI's search crawler can reach the site, which OpenAI asks for, and that Bing has indexed it, since OpenAI names Bing as a search provider for its business plans. Then it looks at whether your pages answer the question in their first lines and other sites describe the brand the way you do. Last, it ranks the fixes. No skill can promise a mention, and this one says so.

### How do I show up in Google AI Overviews and AI Mode?

Google's AI features draw on its normal search index. The page has to be indexed and allowed to show a snippet, and the site must be included under Settings, Search generative AI in Search Console. Included is the default. From there `fan-out-map` covers the sub questions Google may search and `answer-block-rewrite` puts a clean answer at the top of each section.

### Does llms.txt help AI search?

Not for citations, as far as any engine documents. Google says its Search does not use the file. We found no page from OpenAI, Anthropic, Perplexity or Microsoft that says their answers read it, checked in December 2026. The `llms-txt` skill tells you that plainly and still writes a good file when one is useful, which is mostly on documentation sites that coding agents read.

### Does schema markup help AI citations?

Schema helps machines tell who wrote a page and which organisation stands behind it. It is not the reason a page gets cited, and Google no longer shows FAQ rich results. `aeo-schema` writes linked markup that matches the visible page and is honest about what it can do.

### Can I track AI visibility without a paid tool?

Yes. `ai-visibility-baseline` gives you a fixed question set and a log sheet. `citation-tracking` reruns it every month and adds the AI referral traffic from your own analytics. It is slower than a paid tracker, and nothing is filled in for an engine that was not run.

### Does it work outside Claude Code?

The skills are plain Markdown in the open Agent Skills format, so tools that read `SKILL.md` folders can use them. The plugin commands and the agents need Claude Code.

### Do I need Python?

Only for the measuring scripts. They use Python 3 with nothing to install. They read robots.txt, saved pages, answer logs and analytics exports on your computer. One script requests a page from your own site as each AI agent, and only when you run it. Without Python the skills still work, and Claude does the counting by hand.

### Will it publish or change anything on my site?

No. Every robots.txt rule, page, schema block and outreach message is a draft for you to approve and apply.

### Is it free?

Yes. Everything here is under the MIT licence. You only need your own Claude plan.

## More Claude skills like these

All sets install the same way and work together. The hub that lists them all is [360 Marketing · Claude Skills](https://github.com/threadali/claude-marketing-skills).

| Skill set | What it helps with |
|---|---|
| [Page One](https://github.com/threadali/claude-seo-skills) | SEO audits, keyword research, topical maps and content briefs |
| [SEO Agency Autopilot](https://github.com/threadali/claude-seo-agency) | Running an SEO agency day to day |
| [Human Touch](https://github.com/threadali/claude-copywriting) | Copywriting that reads like a person |
| [Press Worthy](https://github.com/threadali/claude-digital-pr) | Digital PR and earned coverage |
| [Converted](https://github.com/threadali/claude-cro) | Conversion rate optimisation |
| [Measured](https://github.com/threadali/claude-tracking-analytics) | Analytics and tracking |
| [Fast Lane](https://github.com/threadali/claude-page-speed) | Web performance and Core Web Vitals |
| [Click Magnet](https://github.com/threadali/claude-ads-skills) | Paid ads |
| [Feed Worthy](https://github.com/threadali/claude-social-media) | Social media content |
| [Inbox Ready](https://github.com/threadali/claude-email-marketing) | Email marketing |
| [Pipeline Full](https://github.com/threadali/claude-sales-skills) | Sales |
| [Scroll Stopper](https://github.com/threadali/claude-video-skills) | Short video |
| [Pixel Perfect](https://github.com/threadali/claude-design-skills) | Design |
| [Ship It](https://github.com/threadali/claude-web-dev) | Web development |
| [Locked Down](https://github.com/threadali/claude-website-security) | Security |

## Why I built this

I run an SEO agency, and more of our clients' buyers now ask an assistant before they search. These are the methods my team uses to get clients named in those answers. I wanted Claude to work the same way we do, with the same checks, so the output is something you can ship.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories. To check the repo before a pull request run `python scripts/validate.py` and `python scripts/test_scripts.py`. After a change to a skill description, also run the trigger check in `scripts/trigger_check.py`. It prints a test of 152 phrases for Claude to match to a skill from the descriptions alone, then scores the answers.

## Credits

Made by Ali Sheikh. [Website](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
