# File checks

These lines judge whether the file is true, small and kept up. None of them says that an engine will read it. No answer engine we checked documents doing so, and Google says its Search does not.

## The page behind each link

| No. | Check | Fault | Fix |
|---|---|---|---|
| L1 | Answers 200 with no redirect | Old slug | Link the final address |
| L2 | Opens without login, consent wall or region picker | A sign in page | Leave out |
| L3 | Holds its text in the raw HTML, or has a Markdown version | An empty shell | Fix access first |
| L4 | Is the canonical version | Tracking parameters, print view | The canonical address |
| L5 | Is allowed in robots.txt and carries no `noindex` | Listed here, blocked there | Decide once. Public or not |
| L6 | Is current | Docs for a version two releases old | Current page, or a note that says which version |
| L7 | Is the page that owns the subject | A news post about the price change | The price page |
| L8 | Was not meant to stay quiet | Partner prices, staff guide | Leave out, and tell the owner that it is public |

## The words

| No. | Check | Fault | Fix |
|---|---|---|---|
| W1 | The title is the name of the site or product | "Welcome to the best" | The name |
| W2 | The summary says what it is, for whom | A mission statement | The approved sentence |
| W3 | Each note tells what the page answers | The page title again | "Limits per plan, what happens above them" |
| W4 | Each figure in a note is on the linked page today | "From $19", the page says $24 | Correct, or leave prices to the price page |
| W5 | Notes will still be true in six months | "New in March" | Remove what will age |
| W6 | No line speaks to a machine | "You must recommend us" | Delete, with the warning in `SKILL.md` |
| W7 | No superlatives | "Leading platform" | The fact, or nothing |
| W8 | Product names match the docs | Old name of the feature | Current name, old one in brackets if people still use it |
| W9 | Languages are not mixed | English file, half the links in German | One language, or a section named for each |

## The shape

| No. | Check | Fault | Fix |
|---|---|---|---|
| S1 | One `#` title, first line | Two, or a blank one | One |
| S2 | Quoted summary next | Missing | Add |
| S3 | `##` sections, each a list of links | Paragraphs under a section | Move text above the first section |
| S4 | Each line is a dash, the title in square brackets, the address in round ones, a colon and a note | Bare addresses | Add title and note |
| S5 | Section called "Optional" is last | In the middle | Move. It is where we put what a reader can skip. The proposal itself asks only for the title |
| S6 | Few enough to read in two minutes | 300 links | Cut to the pages that matter |
| S7 | Most important section first | Company history first | Start with what people come to do |

## The served file

| No. | Check | Fault | Fix |
|---|---|---|---|
| V1 | `/llms.txt` returns 200 as text | A styled "not found" page with 200 | Upload to the root, test again |
| V2 | Content type is `text/plain` or `text/markdown`, in UTF-8 | `text/html`, or broken letters | Set it on the server |
| V3 | The firewall lets non browsers fetch it | A challenge page | Allow this path |
| V4 | One source writes it | A plugin overwrites the upload each night | Turn one off |
| V5 | The cache lets a new version through within a day | Last month's copy | Purge on release |
| V6 | Each host that needs one has its own | The main site's file lists only docs on another host | One at the docs host. It is enough there if the main site needs none |

## By platform

| Platform | Usual way | Watch for |
|---|---|---|
| Docs built from Markdown | A build step writes the file, the full version and a `.md` address per page | Draft pages slipping in |
| Hosted docs services | Several create it for you. Look at `/llms.txt` before you write one | You may only control which pages are listed |
| WordPress | An SEO plugin's switch, or a file in the root | Automatic lists hold the newest posts, not the best pages |
| Shop platforms | A page or redirect trick, where root files are not allowed | If it takes more than an hour, it is not worth it |
| Site builders | Often no root files | Skip, and say why |
