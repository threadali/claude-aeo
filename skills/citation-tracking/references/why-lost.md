# Why a citation went away

The table in `SKILL.md` gives the main causes. This list gives the order to test them in, and how to prove each one. Go from the top. The first lines take minutes and rule out faults that no rewriting would fix. Stop at the first cause you can show, and write the proof beside it.

What an engine weighs is not public. The groups "Your page" and "The rival's page" are explanations that fit what you can see, so word them as "most likely".

## First, was it really lost

| No. | Test | If yes |
|---|---|---|
| W1 | Ask three more times in new chats. Does it come back in some | Shaky, not lost |
| W2 | Does the answer show no sources at all this time | The engine did not search. Not a loss |
| W3 | Is another page of yours cited now | A move. Check that it is the page you want |
| W4 | Is the brand still recommended without a link | Mention kept, link lost. Report both |
| W5 | Did the kind of answer change, such as a product panel or a map | Format change by the engine. Mark the month |
| W6 | Did most rivals lose their place at the same time | A change at the engine. Wait a month before spending money |

## Can the page still be reached

| No. | Test | Proof | Fix |
|---|---|---|---|
| W7 | Does the address return 200 without a redirect | Status line | Restore, or one permanent redirect |
| W8 | Is there a new `noindex`, `nosnippet` or canonical to another page | The tag or header | Remove it |
| W9 | Did robots.txt or a firewall rule change | Compare with the saved copy, run `ai-crawler-access` | Undo that line |
| W10 | Is the passage still in the raw HTML | Search the source for the old quoted sentence | Put it back, or print it on the server |
| W11 | Is the page still in Google's and Bing's index | URL inspection in both tools | Fix the reason given there |
| W12 | Did it drop in normal search for the same question | Position in Search Console, before and after | Treat it as a search problem first |
| W13 | Did the server log show the engine's agent before and not since | Log lines with dates | Look for blocks and slow responses on those dates |

## Your page

| No. | Test | Proof | Fix |
|---|---|---|---|
| W14 | Was the quoted sentence edited or removed | Old copy against new copy | Restore that sentence, corrected if needed |
| W15 | Was the page merged, split or shortened | Change log | Give the lost question its own section again |
| W16 | Has a fact expired, such as a price, year or version | The line on the page and the current fact | Correct the fact first, date second |
| W17 | Does another page of yours now answer it with other words | Both passages | Choose one owner for the question, link the other |
| W18 | Did your other pages or profiles start to disagree | Both values with addresses | `entity-building` |

## The rival's page

| No. | What to look for in the winning passage | Proof | Fix |
|---|---|---|---|
| W19 | It names the exact case in the question, such as size, place or job | Their sentence, the word yours lacks | Add the case, if you can serve it truthfully |
| W20 | It gives a figure and yours gives an adjective | Both lines | `information-gain` |
| W21 | It takes a position and yours balances | "Choose A if" against "both have benefits" | State who each option suits |
| W22 | It shows a table or steps where the question asks for one | Both shapes | Change the shape, keep the facts |
| W23 | Its date is newer and its facts differ | Dates and the changed fact | Update when facts changed. Never the date alone |
| W24 | It is first hand, such as a test, photos or a user report | What they did | Do your own test, however small |
| W25 | It is wrong | The error with a source | Report the answer, publish the correct fact clearly. Do not copy the winning claim |

## Outside both pages

| No. | Test | Proof | Fix |
|---|---|---|---|
| W26 | Do most new sources in this topic come from one kind of site | Count the domains by kind | Earn a place there, with `brand-mentions` |
| W27 | Did a news story or a recall change what people want to know | The date and the story | Answer the new question, or accept the month |
| W28 | Did a partner, directory or review page that named you change | Saved copy or the archive | Ask them for a correction |
| W29 | Is it the season | Same question last year, if logged | Note it, plan ahead |
| W30 | Nothing above fits | Lines tested, with results | Write "cause not found" and watch another month |

## Write each loss in this form

> **Q14, Perplexity. Lost.** Now cites [domain], [page]. Theirs says "[passage]". Ours says "[passage]". Most likely cause W20, they give a price range and we do not. Ruled out W7 to W13. Fix, add the range to [page], owner [name], half an hour once the price is confirmed.

## Learn from gains

| No. | Question | Use |
|---|---|---|
| W31 | Which sentence of ours does the answer use, and where on the page is it | Note shape, length and position. After ten gains, look for what they share |
| W32 | What changed on the page in the weeks before | Try the same change on one similar page, and leave another as it is |
| W33 | Is the gain in one engine or several | One engine may be chance. Several at once is worth copying |
| W34 | Did it last two months | Only then add it to the house writing rules |
