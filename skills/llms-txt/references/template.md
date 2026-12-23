# llms.txt template

Replace every value in angle brackets. Delete any line you cannot fill from a page on the site.

```
# <Site or product name>

> <One or two sentences that say what it is, who it is for and how it differs, in the same words the site uses>

<Optional short notes a reader must know, such as the current version or which docs are out of date>

## Docs

- [<Page title>](https://<domain>/<path>.md): <one line on what the page answers>
- [<Page title>](https://<domain>/<path>.md): <one line on what the page answers>

## Guides

- [<Page title>](https://<domain>/<path>/): <one line on what the page answers>

## Company

- [About](https://<domain>/about/): <who runs it, where and since when>
- [Pricing](https://<domain>/pricing/): <plans and what each includes>

## Optional

- [<Page title>](https://<domain>/<path>/): <one line, for pages a reader can skip>
```

## Checks before hand over

1. The file is plain text in Markdown and sits at the root as `/llms.txt`.
2. There is exactly one title line and it is the first line.
3. Every link loads without a login and goes to the canonical address.
4. Every note matches what the linked page says today.
5. Section names are plain words a newcomer would understand.
6. Nothing in the file is addressed to an assistant as an instruction.
