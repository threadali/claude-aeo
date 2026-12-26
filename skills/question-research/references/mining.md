# Mining each source

For each source, what to ask for, how to filter it, what to take and what to leave. Stop a source when about ten items in a row bring nothing new.

## Exports to ask for

| Source | Ask for | Columns that help | Remove before it is sent |
|---|---|---|---|
| Help desk | Last three months, or 200 tickets | Subject, first two customer messages, tag, date | Names, emails, order numbers, attachments |
| Live chat and chatbot | Same period | Visitor messages, page where the chat began, "no answer" flag | Contact fields, free text with addresses |
| Phone | Reception's own notes, or call summaries | Reason for the call | Everything that names a person. Recordings need consent rules checked by the owner |
| Sales | Lost deal reasons, notes of the last ten calls | Question, competitor named, size of buyer | Contact and company names |
| Site search | Last twelve months | Term, searches, results shown, exits | Nothing, though people do type emails into search boxes |
| Forms | Last 100 messages | Message text only | All other fields |
| Returns and cancellations | Reason and free text | Product, time since purchase | Order number |
| Search Console | 16 months, queries with pages | Query, page, impressions, position | Nothing |

## Filters that find questions

**In tickets, chats and forms**

- Punctuation first. Every sentence with a question mark.
- Then openers. "how do I", "can I", "is it", "does it", "do you", "what if", "why does", "is there a way".
- Then hesitation. "before I", "just checking", "not sure if", "stupid question", "am I right that", "will I still".
- Then trouble. "doesn't", "won't", "stopped", "again", "still waiting".
- Then money. "charge", "refund", "cheaper", "included", "extra".

**In Search Console, as a custom regular expression on queries**

```
^(who|what|when|where|why|how|which|can|does|do|is|are|should|will)\b
```

```
^(\S+\s+){7,}\S+$
```

The first finds question openers in English. The second finds queries of eight words or more. Translate the openers for each language the customers use.

**In communities, through any search engine**

| Aim | Search |
|---|---|
| Real worries | `site:<forum> "<problem in plain words>"` |
| Choice | `"<type of product>" "worth it" OR "regret" <forum name>` |
| Shortlists | `"<competitor>" "or" "<competitor>" <forum name>` |
| Leaving | `"switched from <competitor>"` |
| Constraints | `"<type of product>" "for a small" OR "with kids" OR "on a budget"` |

**In reviews, sorted by newest**

- "wish", "expected", "turns out", "should have", "didn't realise", "only downside", "compared to".
- Each one hides a question that was not answered before the sale.

## Check each row before it goes in

| No. | Check | Fault | Fix |
|---|---|---|---|
| R1 | A person asked it, in these words | You tidied it into a headline | Restore the wording |
| R2 | It is one question | "How much is it and how long does it take" | Two rows, same source |
| R3 | It asks something, and does not only name a topic | "Delivery times" | Find the message behind the label |
| R4 | The answer would be yours to give | About a rival's login page | Leave out, or note it as a complaint about them |
| R5 | It is still current | About a version retired years ago | Leave out, note the date |
| R6 | The count is a count | "Very common" | "Seen 7 times in 200 tickets", or empty |
| R7 | Pre sale and post sale are marked apart | Both in one heap | Support questions feed the help centre |
| R8 | The stage fits what the person knows, not the topic | "Why is my back sore" under decision | Symptom means problem stage |
| R9 | The constraint came from the source | You added "for small teams" | Empty, or tag the row "draft" |
| R10 | No person can be recognised | "The bakery on Mill Road asked" | "A bakery asked" |
| R11 | It was not asked by staff, a tester or a bot | Test tickets | Filter out internal addresses first |
| R12 | A rare question with high stakes is kept | Dropped, because it was seen once | Safety, allergy, legal and money questions stay in |

## Check the bank as a whole

| No. | Check | Fault | Fix |
|---|---|---|---|
| B1 | No single source gives more than about half the rows | 90 percent tickets | Support heavy. Add sales and reviews |
| B2 | Questions from people who did not buy are in it | Customers only | Lost deals, abandoned chats, competitor reviews |
| B3 | Each persona has worries that the others do not | Three columns of the same questions | Merge the personas |
| B4 | The problem stage is not empty | All rows name the product | Go to communities, search the symptom |
| B5 | There are questions the business would rather not answer | None | Look at cancellations and three star reviews |
| B6 | One season does not decide it | All tickets from December | Add a quiet month |
| B7 | Ten rows were traced back to their source at random | Not done | Do it. If two or more fail, check all |
