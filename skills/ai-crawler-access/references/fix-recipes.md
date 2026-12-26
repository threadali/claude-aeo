# Fix recipes

Drafts to hand over. Nothing here is applied by the skill. Each recipe ends with the test that proves it, and the way back if it goes wrong.

## Look before you change

Status, redirects and headers in one go.

```
curl -sIL https://<domain>/<page>/
```

The same page as an AI agent, saved with its headers.

```
curl -s -D head.txt -o body.html -A "Mozilla/5.0 (compatible; OAI-SearchBot/1.0)" https://<domain>/<page>/
```

Read `head.txt` for the status and the `server` line, then open `body.html` as text. A 200 with a challenge page looks fine until you read the body.

Some servers answer a header only request differently from a normal one. When `-I` gives an error and the page opens, repeat with a normal request before you report it.

## Replace a short wildcard

1. Write down what the short rule was meant to stop.
2. List real addresses that begin with the same letters. The sitemap is the quickest source.
3. Write the longest rule that still stops the junk. `/p` becomes `/print/`.
4. Run the parser on one junk address and on one page from every main folder.
5. Way back. Keep the old file with its date.

## Let filters out and variants in

```
User-agent: *
Disallow: /*?sort=
Disallow: /*&sort=
Disallow: /*?filter
Disallow: /*&filter
```

Name the parameters that make endless copies. Leave the ones that open a real product. Test with one address of each kind.

## Verify a visitor who says it is a crawler

For vendors that support reverse DNS, look up the address, then look the name up again. Both must agree.

```
nslookup <ip from the log>
nslookup <name that came back>
```

- The name must end in the vendor's own domain, not merely contain it.
- The second lookup must return the first address. Without that step anyone who controls their own reverse record can pass.
- For vendors that publish an IP list, check the address against today's list, not a copy.

## Read a server log without special tools

For the usual combined log format, where the status is the ninth field and the address the seventh. Check one line by eye first, because hosts change the order.

Visits and status codes for one agent.

```
grep -i "oai-searchbot" access.log | awk '{print $9}' | sort | uniq -c | sort -rn
```

The pages it asked for most.

```
grep -i "oai-searchbot" access.log | awk '{print $7}' | sort | uniq -c | sort -rn | head -20
```

Pages it was refused.

```
grep -i "oai-searchbot" access.log | awk '$9==403 || $9==429 {print $7}' | sort | uniq -c | sort -rn | head -20
```

- Do it for each agent apart. Totals hide the one that is refused.
- No visits at all may mean the log sits behind a CDN that answered first. Ask for the CDN's log.
- A log holds visitors' IP addresses, which can be personal data. Work with a copy that keeps only the agent lines, and do not paste addresses into the report.

## What to send the firewall administrator

> Between [time] and [time] our firewall answered [agent name] with [status] on [address]. We want verified visits from this agent to reach public pages. Please add an allow entry that checks the vendor's IP list or reverse DNS, place it above the general bot rule, and leave unverified copies of the name as they are. Please send me the name of the rule that matched, so I can record it.

- Ask for the name of the rule. Without it the same block comes back at the next update.
- Never ask for "allow anything that says OAI-SearchBot". Anyone can send that name.

## Text that arrives by script

| Size of the job | Do | Enough when |
|---|---|---|
| Smallest | Print the opening answer and the main facts in the template, and leave the widget | One part is late, the rest is there |
| Small | Export those pages as static files at build time | Content changes daily or less |
| Medium | Prerender for everyone, not only for bots | The framework has the option |
| Large | Move the template to server rendering | Prices or stock change all day |

A service that shows bots a rendered copy and people the script version is only safe when both say the same thing. Compare them after every release.

## After the change

1. Fetch the live robots.txt again and compare it with the draft, character by character.
2. Purge the CDN cache for that one file.
3. Run both scripts again on the same pages.
4. Ask for a recrawl of the key pages.
5. Read the log again after some days. Look for the refused agents now getting 200.
6. Write the date, the old value, the new value and who applied it in the log of changes.

Say in the report that access makes a citation possible and does not cause one. The next visible sign is in the log, not in an answer.
