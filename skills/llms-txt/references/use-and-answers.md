# Does it do anything here

## Test it for the job it can do

For a docs site the useful question is whether a coding assistant works better with the file. That can be tried in half an hour.

1. Pick five tasks a new developer has, such as "send a test payment" or "check a signature".
2. Give an assistant that can fetch pages the docs home address and task one. Note the pages it opened, the time, and whether the code is right.
3. New session. Same task, and give it the address of `/llms.txt`.
4. Repeat for all five.
5. Compare right answers and pages opened.

| Result | Do |
|---|---|
| Better with the file | Keep it. Tell users in the docs that it exists, since they have to point their tools at it |
| The same | Keep it only if the build makes it for free |
| Worse | Read which page misled it. Usually a stale or vague note |

Five tasks give a hint. Run more before you make a claim in public.

## Read the server log

| No. | Look for | Reads as |
|---|---|---|
| U1 | Requests for `/llms.txt`, by agent, over 30 days | Who asks for it at all |
| U2 | The same agent opening linked pages within minutes | The file may have been used as a map |
| U3 | Requests only from audit tools and your own team | Nobody uses it yet |
| U4 | A search engine's crawler fetching it | It fetches many files. This is not proof of use in answers |
| U5 | Requests that get 403 or 404 | Fix V1 and V3 in `file-checks.md` |

## Answers to give

| The person says | Answer |
|---|---|
| "The audit tool shows a red error" | "It is an optional file. The tool treats a proposal as a rule. I would not count it as a fault." |
| "Will ChatGPT cite us if we add it?" | "OpenAI's pages on search and crawlers do not mention the file, and Google says its Search does not use it. I would not expect a change." |
| "Then why do big sites have one?" | "Many are software firms whose users point coding tools at the docs. That is a real use, and a different one." |
| "Can we use it to keep AI out?" | "No. It gives no permission and takes none away. That is robots.txt and the firewall." |
| "Can it do harm?" | "A wrong or old file can pass on wrong facts, and it may point to pages you forgot were public. So it needs an owner." |
| "Is it like a sitemap?" | "A sitemap lists every page for search engines and is supported by them. This is a short reading list, and no answer engine we checked documents using it." |
| "Should we block it from search?" | "It is a text file and seldom shows. If it does and bothers you, send an `X-Robots-Tag` header with `noindex` for that path." |

## When to recheck the position

Look at the engines' own help pages, not at articles, every quarter and before any promise to a client. Search the help site for "llms.txt". Write down the page, the date and the sentence. If a vendor confirms use, change the verdict for that engine only, and say what it uses the file for.

## Retire it

When nobody will keep it, remove the file and let the address return 404. A missing file costs nothing we know of, and a stale one can mislead. Ask the owner first, and keep a copy.
