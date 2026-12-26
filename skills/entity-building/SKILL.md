---
name: entity-building
description: Make a brand a clear, consistent entity that AI engines and knowledge graphs recognise, with one positioning sentence used everywhere, matching business details across profiles, sameAs links, an about page, author entities, knowledge panel and Wikidata checks, and owned definitions for the niche's key terms. Use when asked to build a brand entity, do entity SEO, get a knowledge panel, fix how AI describes a company, make ChatGPT know a brand, set up Wikidata or sameAs, keep business details consistent, or own the definition of a term in a niche.
metadata:
  version: 2.0.0
---

# Entity building

When a brand is described the same way on its site, its profiles and other people's pages, there is one clear story to repeat, for people and for software. When descriptions disagree, wrong answers become easier to find. How much agreement moves an AI answer has not been measured in public, so step 9 checks it on your own brand.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules

**Go ahead without asking**
- Read every public surface and list the differences.
- Draft the positioning sentence, the about page and each profile text.

**Ask first**
- The positioning sentence. Nothing is rolled out before a yes.
- Every profile, listing or registry change. The person makes it.
- Publishing an address, a founder's name or a founding date that is not public.
- Claiming a knowledge panel, which needs the owner's own account.

**Never**
- Write or commission a Wikipedia article about the client. Its conflict of interest rules advise against it, paid editing must be disclosed there, and articles without independent coverage get removed. Independent coverage comes first.
- Create a Wikidata item that does not meet its notability rules, or cite only the brand's own site.
- Create fake people, credentials, awards or profiles.
- Pick between two conflicting facts on your own.

## Know the case first

| Case | What changes |
|---|---|
| Rebrand or new name | The old name is the main problem. List every place it survives, and keep one sentence on the about page that links old to new |
| New focus, same name | Category and description are wrong, name is fine |
| Name shared with a word, place or other firm | Always pair the name with its category. Expect mix ups |
| Local business | Name, address and phone exact, business profile and maps first |
| Person as brand | The person and the company are two entities that point to each other |
| Several brands in a group | Each has its own sentence. The group page explains who owns what |
| Company better known by its product | Say both names in one sentence, on both pages |
| Young company, no coverage | Own surfaces and registers first. Skip Wikidata for now |

## Inputs and where facts come from

| Input | Needed | What it adds | When missing |
|---|---|---|---|
| Legal name, brand name, address, phone, founding date, founders | Yes | The approved row | Ask in one message, with what you found already filled in |
| What it sells, to whom, how it differs | Yes | The sentence | Draft three from the site and sales notes |
| List of profiles and who holds the logins | Yes | What can be changed | Search, then ask to confirm |
| Old names, addresses and numbers | Helps | Finding leftovers | Look in old pages and press |
| How AI describes the brand | Helps | Which errors matter | "skipped: no baseline" |
| Access to business profiles | Helps | Hidden fields | "skipped: no profile access" |

**Order of trust.** The owner, the official company register, the site's legal page, then profiles. The register proves the legal name, not the brand name. If two trusted sources disagree, show both and ask.

## Step 1. Write the positioning sentence

What it is, for whom, and how it differs, in one plain sentence.

| Part | Test |
|---|---|
| Category | A stranger would search for this word |
| For whom | Excludes somebody |
| Difference | Checkable, and not true of every rival |
| Length | Ideally 15 to 30 words, sayable in one breath |

- Weak. "A tool for CRM".
- Strong. "[Brand] is payroll software for UK dental groups with five to fifty staff that files directly with the tax office."

Offer three versions with a recommendation. Then cut the approved one to three lengths, since fields differ. One line for bios, the sentence itself, and a short paragraph. All three keep the same category and audience words.

No "leading", "innovative" or "solutions". They fit everyone, so they identify no one.

## Step 2. List every surface

| Group | Surfaces |
|---|---|
| Own site | Home, about, contact, footer, legal pages, author bios, careers, press page, help centre, markup, meta descriptions |
| Maps and business | Google Business Profile, Bing Places, Apple Business Connect, official register |
| Social | LinkedIn company page, YouTube, X, Facebook, Instagram, GitHub where it fits |
| Reviews | Trustpilot, G2, Capterra, Tripadvisor or those of the sector |
| Directories | Trade bodies, chambers, sector lists |
| Commerce and apps | Marketplaces, app stores, browser extension stores, integration directories |
| Data | Wikidata, Crunchbase, open company data |
| Others' pages | Partners, investors, event speaker pages, press, podcasts |
| People | LinkedIn pages of founders and authors |

Search the name, each old name, the phone number in quotes and the old address in quotes. In our work, leftovers turn up under numbers more often than names.

For what to read on each surface, use `references/surface-checks.md`. It has 43 numbered lines for the sentence, the site, maps, profiles, people and shared data, each with the fault and the fix.

## Step 3. Find every mismatch

```
python "${CLAUDE_SKILL_DIR}/scripts/entity_consistency.py" --template > surfaces.csv
python "${CLAUDE_SKILL_DIR}/scripts/entity_consistency.py" surfaces.csv
```

Put the owner's facts in the row named "approved", then one row per surface as it reads today. The script ignores formatting and lists real differences. Read the descriptions yourself, one by one.

| Difference | Priority |
|---|---|
| Wrong category or audience on a large profile | First. In our work such pages often turn up among the sources of an answer |
| Old name still live as the main name | First |
| Wrong phone or address | First for local business |
| Old description on a small directory | Later, in one batch |
| Formatting only ("St" and "Street") | Ignore |
| Duplicate profile | Merge or remove through the platform, owner's yes needed |

## Step 4. Build the about page

The page anyone should be able to rely on for facts. In this order.

1. The positioning sentence, word for word, as the first line.
2. What it does, in three to five plain lines.
3. Facts as a small table. Legal name, founded, founders, head office, areas served, size if public.
4. Who runs it, with names, roles and links to bio pages.
5. How it started, two short paragraphs, with the old name if there was one.
6. Proof with dates. Registrations, memberships, named partners who agreed.
7. Contact.
8. Links to every official profile.

No page shows two different founding years. No count without a date.

## Step 5. Connect the profiles

- Organization markup with `sameAs` for each official profile, made with `aeo-schema`.
- Each profile links back to the same home address.
- Same logo file and same name form on all.
- Profiles nobody maintains are updated once and pointed at the live one, or closed with the owner's yes.

**Order of work.** Own site today. Then the business profile and LinkedIn. Then review sites. Then the directories that rank on page one for the brand name. Then the rest in a batch.

## Step 6. Check the knowledge graph

| What you find | Do |
|---|---|
| Panel, facts right | Claim it if not claimed, keep a screenshot |
| Panel, facts wrong | Fix the source it draws on, then suggest an edit from the claimed panel |
| Panel for another entity with the same name | Strengthen the category beside the name everywhere |
| No panel | Normal for most firms. Continue with sources. Do not promise one |
| Wikidata item exists | Correct it with independent references, and declare the connection |
| No item, with several independent sources | The owner may add one, following the notability rules |
| No item, no independent sources | Skip. Earn coverage with `brand-mentions` |

## Step 7. Build author entities

- One page per real author. Name, role, relevant experience, photo, published work, public profiles.
- The same name form everywhere.
- The bio proves the topic. "Fitted boilers for 14 years" helps on boiler pages, "passionate writer" helps nowhere.
- Past authors stay on their articles, with a bio that says they have left.

## Step 8. Own a few definitions

Choose three to five terms where the brand says something others do not.

| Test | Keep |
|---|---|
| Buyers use the term, or will after reading | Yes |
| The big reference sites already define it well | Leave it |
| The brand's framing changes what a reader does | Yes |
| It is a made up trademark word nobody asks about | Leave it |

One page owns each definition, two sentences first and an example after. Other pages use the same core claim in varied wording, and link to it.

## Step 9. See whether it worked

Log lines W1 to W5 of `references/hard-cases.md` before the first change and again a month or more later. The same file covers a new name, a shared name, facts in conflict and the five questions to answer before anyone adds a Wikidata item.

## Score the entity

| Category | Points | Full marks |
|---|---|---|
| Approved sentence, used first on home, about and main profiles | 25 | All of them |
| Facts consistent across surfaces | 25 | The script reports 95 percent or more |
| About page complete | 15 | All eight parts |
| Profiles linked both ways | 15 | Markup and backlinks |
| People | 10 | Every author real, with a bio |
| Independent confirmation | 10 | Several outside sources saying the same thing |

Pass is 75 as a starting value you can change, with an approved sentence. Without approval the job is a proposal, whatever the points.

## Look where a careless pass does not

- Email signatures, invoices and PDF letterheads.
- Text in the banner image on social profiles.
- The Organization description in markup.
- Boilerplate at the end of old press releases.
- App store developer names.
- Podcast and event bios of the founder.
- A second business profile from an old address.
- Job adverts, which repeat the old story for years.
- Domain redirects from the former name that no longer work.

## Ask only when it changes the work

- "Which of these three sentences is right?" Recommend one, with the reason.
- "Is the old name still used anywhere on purpose?" Assume no.
- "May the address be public?" Recommend service area only when customers do not visit.

## Done when

- The sentence was approved in words, not by silence.
- Every surface found has a row, with who can change it, and its lines in `references/surface-checks.md` are marked.
- The before state of lines W1 to W5 is saved.
- Every difference has a fix, and the ones the person applied were opened again and read.
- Profiles still waiting are listed with the holder of the login.

## Write up

**The sentence,** three lengths, marked "for approval".

**Consistency (one line).** "31 facts compared, 9 differ" from the script.

**Surfaces (table, also `surfaces.csv`)**

| Surface | Address | Field | Reads now | Should read | Who changes it | Priority |
|---|---|---|---|---|---|---|

**About page outline or draft.**

**Definitions (table).** Term, two sentence definition, page that owns it.

**Actions (table)**

| No. | Action | Effort | Expected effect | Needs approval |
|---|---|---|---|---|

**Still open (bullets).** Conflicting facts, missing logins, panel state.

## Illustration

*Meta, once Facebook, Inc. A public rebrand everyone remembers.*

- The company [announced the name Meta](https://about.fb.com/news/2021/10/facebook-company-is-now-meta/) on 28 October 2021. Facebook stayed as the name of one product.
- After such a change, "Facebook" can be right on one page and wrong on the next. The surface list needs a column for which entity each page is about, company or product.
- About page line that settles it. "Meta, formerly called Facebook, is the company behind Facebook, Instagram and WhatsApp."
- For a small firm the same line matters more, because fewer outside sources will explain the change for it.

## Hand-offs

- `aeo-schema` with the approved row and the profile list.
- `brand-mentions` with the sentence to give to partners and press.
- `ai-answer-correction` for each wrong AI statement, with the source you found.
- `ai-visibility-baseline` to read the descriptions again later.
