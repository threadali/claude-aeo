# How to make each fix

Smallest first. Each entry says where to make the change, how to do it without breaking something else, and how to prove it worked. Draft all of them. Apply only what the owner approved.

## Minutes

| Fix | Where | Method | Proof |
|---|---|---|---|
| Wrong fact in the footer or header | Theme or template settings, one place | Change it once, clear the site cache, then search the page source for the old wording | The old wording is gone on three different page types |
| Stray `noindex` or `nosnippet` | SEO plugin, page settings, or the server config for headers | Find which layer prints it before you edit. The tag and the header can come from two places | `curl -sI <address>` and the page source both show nothing |
| Author missing | Post settings, then the author's profile | Pick the real author, fill the biography, make the byline a link | The byline shows on the page and in the markup |
| Updated date missing | Theme setting or template | Print the content's own modified date. Do not print today's date | Reload tomorrow. The date has not moved |
| Superlative with no proof | The page, then the description fields | Delete the word and keep the fact. "Leading plumber since 1998" becomes "Plumber since 1998" | Search the site for the phrase |
| Old description on a profile you control | The profile | Paste the approved sentence, cut to fit if needed | Copy it back and compare |

## Hours

| Fix | Method | Watch for |
|---|---|---|
| Opening answer on a page | Write the one sentence answer. Put it directly under the H1. Move the old introduction below it, then cut what repeats | A hero block that is a picture. Add the sentence as text, not as part of the picture |
| Label headings | List every H2 on the five pages. Write the question each section really answers. If you cannot, the section has no answer and needs one | Links to the old heading anchors. Keep the old `id` |
| Folded answers | Keep the accordion if the design needs it, and print its text in the HTML. Bring the single best answer out into the open | Two copies of the text, one for phones |
| One fact, many versions | Make a sheet with one row per place. Correct the source of truth first, then the pages, then profiles, then documents | Pages in other languages |
| AI referral group in analytics | Follow `citation-tracking` | History before the change stays ungrouped in some tools. Note the start date |

## Days

| Fix | Method | Watch for |
|---|---|---|
| Two pages for one question | Compare visits, links and facts. Choose the owner page. Move across every fact only the weaker page has. Redirect the weaker address and update internal links | Never redirect before the facts have moved. Needs a yes |
| Rows of swapped town or product text | Sort the pages into three groups. Real local facts exist, facts can be collected, nothing to say. Improve the first two and fold the third into one page | Ask before removing any address |
| Picture tables | Rebuild as HTML with units in the header. Keep the picture if it helps, and add alt text with the key figure | Figures misread from the picture. Check them against the source |
| Claims with no proof | One list for the owner with claim, address and what would prove it. Set one date for replies. After it, soften or remove with a yes | Do not soften a claim into one that is still untrue |

## Weeks

| Fix | Method | Watch for |
|---|---|---|
| Server rendering | Start with the one template behind the most valuable questions. Compare raw and rendered text before and after | Prices and stock, often the last part still loaded by script |
| Original data | Start from records the business already keeps. Follow `information-gain` | Small samples. Say the number |
| Reviews and mentions | A steady request after each finished job beats one campaign | Rewards for reviews. Read the platform's rules first |

## Needs approval before anything is touched

Deleting or merging pages, redirects, changing the brand description, publishing customer names, changing a price or a guarantee, contact with third parties, and any plugin or theme change. Give the owner the before, the after, what could go wrong and how to undo it.

## Check a fix the same way every time

1. Load the live address in a private window, with the cache cleared.
2. Search the raw HTML for the new wording and for the old.
3. Look at a phone width, since some builders keep a second copy.
4. Look at the markup, the meta description and the social description for the same fact.
5. Run the check that failed again and write the new result beside the old one.
