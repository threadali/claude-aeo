"""List what a rewrite lost or added. Standard library only, no network.

Usage
  python facts_diff.py old.html new.html
  python facts_diff.py old.md new.md

It compares figures, links, image addresses, headings and heading ids, and prints each one that is in only one
version, with the words around it. It points, it does not judge. A figure can be missing because it was wrong,
and a fact with no figure in it is not seen at all, so the written fact list still has to be checked by hand.
"""
import re
import sys
from collections import Counter
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "template", "svg"}
FIGURE = re.compile(r"[$€£]?\s?\d+(?:[.,:/]\d+)*\s?(?:%|percent\b|[A-Za-z]+)?")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip, self.head = 0, None
        self.text, self.links, self.images, self.heads, self.ids = [], [], [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in SKIP:
            self.skip += 1
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "img" and a.get("src"):
            self.images.append(a["src"])
        elif re.fullmatch(r"h[1-6]", tag):
            self.head = []
            if a.get("id"):
                self.ids.append(a["id"])
        if tag not in ("a", "b", "i", "em", "strong", "span"):
            self.text.append(" ")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        elif re.fullmatch(r"h[1-6]", tag) and self.head is not None:
            self.heads.append(" ".join("".join(self.head).split()))
            self.head = None
        if tag not in ("a", "b", "i", "em", "strong", "span"):
            self.text.append(" ")

    def handle_data(self, data):
        if not self.skip:
            self.text.append(data)
            if self.head is not None:
                self.head.append(data)


def load(path):
    with open(path, encoding="utf-8-sig", errors="replace") as handle:
        raw = handle.read()
    if path.lower().endswith((".md", ".txt")):
        images = re.findall(r"!\[[^\]]*\]\(([^)\s]+)", raw)
        links = re.findall(r"(?<!!)\[[^\]]*\]\(([^)\s]+)", raw)
        heads = [h.strip() for h in re.findall(r"(?m)^#{1,6}\s+(.+)$", raw)]
        body = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", raw)
        body = re.sub(r"(?m)^\s*\d+\.\s", " ", body)  # a list marker is not a figure
        return " ".join(body.split()), links, images, heads, []
    page = Page()
    page.feed(raw)
    page.close()
    return " ".join("".join(page.text).split()), page.links, page.images, page.heads, page.ids


def figures(text):
    """Map each figure, with the word after it, to the words around its first use."""
    found, count = {}, Counter()
    for m in FIGURE.finditer(text):
        key = re.sub(r"\s+", " ", m.group(0)).strip().lower()
        found.setdefault(key, text[max(0, m.start() - 45):m.end() + 35].strip())
        count[key] += 1
    return found, count


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    old, new = load(argv[0]), load(argv[1])
    (old_figs, _), (new_figs, _) = figures(old[0]), figures(new[0])
    numbers = {re.sub(r"[^\d.,]", "", k) for k in new_figs}
    gone = [k for k in old_figs if k not in new_figs]
    added = [k for k in new_figs if k not in old_figs]
    print(f"words before {len(old[0].split())}, after {len(new[0].split())}")
    print(f"figures before {len(old_figs)}, after {len(new_figs)}, missing {len(gone)}, added {len(added)}\n")
    print("| Figure missing from the new version | Words around it in the old one | Same number still there |\n|---|---|---|")
    for k in gone:
        still = "yes, next to another word" if re.sub(r"[^\d.,]", "", k) in numbers else "no"
        print(f"| {k.replace('|', '/')} | {old_figs[k].replace('|', '/')} | {still} |")
    print("\n| Figure added, needs a source | Words around it |\n|---|---|")
    for k in added:
        print(f"| {k.replace('|', '/')} | {new_figs[k].replace('|', '/')} |")
    for label, i in (("links", 1), ("images", 2), ("headings", 3), ("heading ids", 4)):
        lost = [x for x in dict.fromkeys(old[i]) if x not in new[i]]
        print(f"\n{label} missing from the new version: {len(lost)}")
        for x in lost[:40]:
            print("-", x[:140])
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
