# Checks on facts, table and text

Run F lines while filling `facts.csv`, T lines on the finished table, W lines on the text and P lines on the live page. A fault on F1 to F6 for a named rival means the claim comes out until it is fixed.

## Each fact about a rival

| No. | Check | Fault | Fix |
|---|---|---|---|
| F1 | The source page opens today and shows this exact fact | A blog post quoting an old price page | Go to the rival's own page |
| F2 | Country, currency, tax and billing period are written down | "$20" from a page that switches by location | Note all four, and which location you viewed from |
| F3 | The plan level is the same in every column | Our business plan against their free one | One typical buyer, one plan each |
| F4 | An absence is proven | "No API", because you did not see one | Their documentation or their support says no. Otherwise "not listed on [page], [date]" |
| F5 | A limit is current and has its unit | "10 GB", per user or per company unknown | Quote the line from the plan page |
| F6 | A certificate is on the issuer's list or the rival's trust page | "Probably compliant" | Leave out |
| F7 | A performance figure comes from our own dated test with the method shown, or is named as somebody else's | "Twice as fast" from their advert, or ours | Say whose claim it is, or remove it |
| F8 | A review theme has at least a few recent reviews behind it, with links | One angry review | Leave out, or say "one reviewer" and ask if it is worth the space |
| F9 | Promotions are not taken for prices | First three months at half price | Normal price first, offer in brackets with the end date |
| F10 | Name, owner and status of the rival are current | A brand that was merged last year | Say what became of it |
| F11 | A copy of the source is saved with its date | Only the address | Save it as a picture or PDF |

## Our own facts

| No. | Check | Fault | Fix |
|---|---|---|---|
| O1 | Each value is on our public site too | The comparison is the only page that says it | Publish it there first |
| O2 | Planned features are not in the table | "Coming soon" as a yes | "No", with the plan in the text only if it is public |
| O3 | The limits have been named by someone who talks to customers | "Our weakness is that we care too much" | Read lost deals and support tickets |
| O4 | Our price includes what the buyer must also buy | Set up fee left out | Add it to the first year cost |

## Table

| No. | Check | Fault | Fix |
|---|---|---|---|
| T1 | One question per row | "Price and support" | Two rows |
| T2 | Row names are what buyers ask | "Omnichannel capability" | "Works with WhatsApp" |
| T3 | Each cell can be read alone | "Same", "as left", a tick | The value in words |
| T4 | No row where all options are equal, unless buyers worry about it | Ten rows of "Yes" | One sentence under the table, "All four have [things]" |
| T5 | The first three rows split the options | They show our strengths | Order by what decides |
| T6 | "Best", "limited" and "good" do not appear in cells | "Limited reporting" | "3 fixed reports, no custom ones" |
| T7 | "Not confirmed" is not spread over half a column | Six of ten cells | Drop that option, or those rows |
| T8 | It is one real table with a header row, on phones as well | Two copies in the HTML, one hidden | One table that scrolls |

## Text

| No. | Check | Fault | Fix |
|---|---|---|---|
| W1 | Title promises what the page does | "Why we beat [rival]" | "[A] or [B], which suits [buyer]" |
| W2 | The verdict stands before the first picture and advert | Three paragraphs of introduction | Move it up |
| W3 | Disclosure is in the first screen | In the footer | One line under the verdict |
| W4 | The section on the rival holds a real strength in its first two sentences | It starts with "However" | Lead with who it suits |
| W5 | Verbs are even on both sides | They "claim", we "offer" | The same verb for both |
| W6 | Nothing is said about the motives of the rival | "They want to lock you in" | "Contracts run 12 months, notice is 60 days" |
| W7 | Someone who should pick neither is told | Missing | One sentence, when true |
| W8 | Buttons say where they lead | "Get the best one" | "See [Client] plans" |

## On the live page

| No. | Check | Fault | Fix |
|---|---|---|---|
| P1 | Verdict and table are in the raw HTML | Loaded by a table plugin's script | Print on the server |
| P2 | The check date shown is the date facts were checked | It equals the publish date of the template | A field that a person sets |
| P3 | No review stars in the markup for our own scores | Product with `aggregateRating` made from our table | Remove |
| P4 | Pages on our site that compare the same pair agree | The older page has another price | Redirect it, or correct both |
| P5 | An address for corrections is on the page | None | "Spotted an error? Write to [address]" |
| P6 | An owner has the next check in a calendar | "We will keep it up to date" | Name and date |
