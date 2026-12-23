# The agent team

A team of Claude Code agents that work like a real AEO agency. You talk to the AEO account lead. The lead plans the work, hands each part to the right specialist, checks what comes back and gives you one result. Nothing is sent, published or changed outside your project without your approval.

| Agent | Does | Skills it uses |
|---|---|---|
| `aeo-account-lead` | Plans, hands off, checks and reports back | all, through the team |
| `ai-visibility-analyst` | Access checks, audits, baselines, question research, gap grading, one engine checks, llms.txt | ai-crawler-access, aeo-audit, ai-visibility-baseline, question-research, answer-gap-grading, ai-engine-playbook, llms-txt |
| `entity-builder` | Positioning, profiles, knowledge graph, mentions, corrections | entity-building, brand-mentions, ai-answer-correction |
| `answer-content-writer` | Fan-out maps, answer pages, rewrites, FAQs, featured snippets, comparisons, original data | fan-out-map, information-gain, answer-first-writing, answer-block-rewrite, faq-blocks, featured-snippets, comparison-answers |
| `schema-specialist` | Linked structured data for brand, authors, pages and research | aeo-schema |
| `citation-tracker` | Monthly reruns, share of voice, AI referral traffic, lost citations | citation-tracking, ai-visibility-baseline |

## How a job flows
1. You ask the lead, for example "get example.com recommended when people ask AI for the best tool in our niche".
2. The lead restates the brief in five lines and plans the tasks.
3. Each specialist gets a short brief with the goal, inputs, scope and what done looks like.
4. The lead checks each result against the skill's rules and sends back anything with a gap.
5. You get one answer with the conclusion first, then the plan, then open questions with a recommended answer for each.

## Hand-off rules every agent follows
- Specialists draft. You approve. Nothing is published, posted, sent or deployed by an agent.
- Missing data is marked "not counted" or "not checked", never guessed.
- Risky tactics get one plain warning, then the decision is yours.
