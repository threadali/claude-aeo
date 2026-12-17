# Answerable · Claude AEO Skills and Agents

Become the answer ChatGPT, Perplexity and Google AI give with Claude AEO skills and agents for answer engine optimization, AI search visibility, citations and entity building. Install once and ask Claude Code to audit, write or track.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#quick-start)

## Quick start

In Claude Code run

```
/plugin marketplace add threadali/answerable-aeo-claude-skills
/plugin install answerable-aeo@answerable-aeo
```

Then just ask. "Can ChatGPT and Perplexity see example.com", "Which questions should we answer first to get cited" or "Write an answer page for how long does a home battery last". Claude picks the right skill by itself.

## What you get

Sixteen skills that follow one method from access to tracking, and a team of six agents that run them like an agency.

```mermaid
flowchart LR
  A[Check] --> B[Plan]
  B --> C[Answer]
  C --> D[Track]
  D --> C
```

| Skill | Ask it to |
|---|---|
| `ai-crawler-access` | Check that AI assistants can fetch and cite the site, and block training without losing answers |
| `aeo-audit` | Score a site's AI answer readiness and rank every fix by impact and effort |
| `ai-visibility-baseline` | Log who AI engines cite and how they describe the brand today |
| `question-research` | Find the real questions buyers ask, from support, sales and reviews first |
| `answer-gap-grading` | Rank questions by how weak AI answers are and what proof the business can add |
| `fan-out-map` | Split one question into the sub questions AI engines search, then plan the headings |
| `answer-first-writing` | Write a page where every section answers its own question and is worth quoting |
| `answer-block-rewrite` | Fix pages that rank but never get cited, section by section, on the same URL |
| `faq-blocks` | Write short FAQ answers that engines can lift as they are |
| `information-gain` | Turn the business's own records into citable facts and data studies |
| `comparison-answers` | Build fair versus, alternatives and best for pages that engines trust |
| `aeo-schema` | Link brand, author, article and FAQ markup so machines know who said what |
| `entity-building` | Make the brand one clear, consistent entity everywhere it appears |
| `brand-mentions` | Earn the reviews, press and community mentions that AI recommendations lean on |
| `ai-answer-correction` | Fix wrong things AI says about the brand at their source |
| `citation-tracking` | Report citations, share of voice and AI referral traffic every month |

### The agent team

Talk to `aeo-account-lead`. It plans the job and hands parts to the AI visibility analyst, entity builder, answer content writer, schema specialist and citation tracker, then checks their work and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

## How it behaves

Every skill restates your brief, works from your data, and marks anything it could not check as not checked instead of guessing. It never invents an AI answer it did not see, a statistic or a review. Suggestions stay suggestions until you confirm them. Nothing is published, posted or sent for you.

## Why I built this

I run an SEO agency, and more of our clients' buyers now ask an assistant before they search. These are the methods my team uses to get clients named in those answers. I wanted Claude to work the same way we do, with the same checks, so the output is something you can ship.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories.

## Credits

Made by Ali Sheikh. [Rank Arrow](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
