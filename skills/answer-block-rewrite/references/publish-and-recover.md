# Applying the rewrite without breaking the page

For whoever makes the change. The skill drafts, a person applies.

## The fact list

Make it before the first edit. One row per fact, link, image and promise on the old page.

| Id | Fact, in the page's words | Section | True today | Source | Where it is in the new version |
|---|---|---|---|---|---|
| F1 | | | yes, no or ask | | section, "corrected to", or "removed with a yes from" |

- Facts without figures are the ones that get lost. "Installed by our own staff" has no number and may be the reason someone chose the firm.
- Count promises too. A guarantee that vanishes in a rewrite can turn into a complaint.
- After the rewrite, no cell in the last column may be empty.

## Compare the two versions

```
python "${CLAUDE_SKILL_DIR}/scripts/facts_diff.py" old.html new.html
```

| It reports | Do |
|---|---|
| A figure is missing and you removed it on purpose | Note why in the fact list |
| A figure is missing and you do not know why | Put it back, then decide |
| A figure was added | Give its source, or take it out. This is how invented numbers are caught |
| The same number is still there next to another word | Read both. "12 years" that became "12 months" shows here |
| A link is missing | Restore it, unless the target is dead |
| A heading id is missing | Keep the old id on the new heading |

## In the editor

| No. | Check | Why |
|---|---|---|
| Z1 | Work on a copy or a staged version, not on the live page | Some builders publish parts as you go |
| Z2 | Export or duplicate the page first | The undo history may end with the session |
| Z3 | Change the text inside the existing block | A new block can lose its style, id and tracking |
| Z4 | Look for a second copy for phones | Old text stays live there |
| Z5 | Check whether the block is used on other pages | A shared block changes everywhere |
| Z6 | Paste as plain text | Pasted styling breaks headings and tables |
| Z7 | Use the heading level, not bold | Only real headings split the page |
| Z8 | Print FAQ and tab text in the page source | Some widgets load it on click |
| Z9 | Update the field that feeds the markup | Visible text and markup drift apart |
| Z10 | Leave the address field alone | A changed title may change the address by itself |
| Z11 | Stop the date from moving when only words changed | Some themes print the time of the last save |
| Z12 | Clear the site cache and the CDN for this address | Or the check afterwards reads the old page |

## After publishing

1. Open the page in a private window, on a computer and on a phone.
2. Search the raw source for one new sentence from each changed section, and for the old opening line.
3. Click every link in the changed sections, and each contents link.
4. Read the page once from top to bottom. Pieces edited apart can say the same thing twice.
5. Ask for a recrawl.
6. Send the question ids and the date to `citation-tracking`.

## Change log to keep with the page

```
Date        <day it went live>
Address     <unchanged, or old and new>
Question    <target question>
Changed     <section, old heading, new heading>
Added       <section, and the source of its new fact>
Removed     <what, who agreed>
Untouched   <sections left as they were, and why>
Before      <position, clicks, cited yes or no, date measured>
Look again  <date and name>
```

## If things get worse

Look at the cause before you undo anything.

| What you see | Likely cause | Do |
|---|---|---|
| Clicks fall and position holds | The answer now shows in the results, or the title changed | Compare the title first. Check whether the page is cited, which may be the trade you made |
| Position falls for one query | A section or a phrase that query needed is gone | Find it in the saved copy, restore that section |
| Position falls for all queries | Something technical | Check `noindex`, canonical, redirects and the raw HTML before the text |
| Everything moved, and other pages too | A wider change | Compare with pages you did not touch. If they moved as well, wait |
| Nothing changed at all | Not recrawled | Compare the date of the last crawl with the date you published |
| Cited, and the wrong sentence is quoted | Another section says it more plainly | Fix that section |

Keep at least a few untouched pages of the same kind as a comparison. Without them, a general change in the market looks like the result of your work.

## Many pages at once

1. Sort by value. The page nearest to a sale, and already ranking, comes first.
2. Rewrite one page of each template and let the owner read it before the rest.
3. Fix template faults once, in the template.
4. Publish in groups of a size you can still check by hand, a week or so apart. A mistake then stays small and a result can be traced.
5. Keep one fact sheet for the whole set, so that a price is the same everywhere.
6. Do not run one instruction over all pages and publish the output. Each page has a sentence that only a reader would have kept.
