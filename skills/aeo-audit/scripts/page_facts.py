"""Measure one saved page for answer readiness. Standard library only, no network.

Usage
  python page_facts.py page.html                      facts, section table and suspects
  python page_facts.py draft.md                       works on Markdown drafts too
  python page_facts.py page.html --json               everything as JSON
  python page_facts.py raw.html --against rendered.html
        compares the HTML the server sent with the HTML after scripts ran, and lists what is missing

The script counts and points. It does not judge meaning. Read every line it lists before reporting it.
"""
import json
import re
import sys
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "template", "svg", "iframe", "select"}
CHROME = {"nav", "footer", "aside", "form"}
BLOCK = {"p", "li", "td", "th", "dt", "dd", "blockquote", "figcaption", "summary", "button", "pre", "div", "section", "article", "br", "tr"}
HEADS = {"h1", "h2", "h3", "h4", "h5", "h6"}
VOID = {"br", "img", "meta", "link", "input", "hr", "source", "area", "base", "col", "embed", "track", "wbr"}
ASKS = re.compile(r"^(what|why|how|when|where|who|which|can|could|do|does|did|is|are|was|will|would|should|has|have)\b", re.I)
WARMUP = re.compile(r"^(in today|in the (modern|digital|ever)|many (people|homeowners|businesses|companies)|have you ever|"
                    r"when it comes to|welcome to|it('s| is) no secret|as we all know|let('s| us) (dive|explore|take)|"
                    r"in this (article|post|guide|section)|are you (looking|wondering)|if you('re| are) (looking|wondering|reading)|"
                    r"nowadays|these days)", re.I)
CROSSREF = re.compile(r"\b(as (mentioned|noted|discussed|explained|shown|stated) (above|below|earlier|previously|before)|"
                      r"see (above|below)|(mentioned|listed|described) (above|below|earlier)|the (above|former|latter)|"
                      r"in the (previous|next|last) section|as we saw)\b", re.I)
PRONOUN = re.compile(r"^(it|this|that|these|those|they|he|she|such)\b", re.I)
HEDGE = re.compile(r"\b(it depends|may vary|results vary|prices vary|contact us (for|to)|consult a professional|"
                   r"it can vary|varies from)\b", re.I)
PRAISE = re.compile(r"\b(best in class|world class|cutting edge|industry leading|leading provider|state of the art|"
                    r"unmatched|second to none|game chang\w+|revolutionary|seamless\w*|#1)\b", re.I)
UPDATED = re.compile(r"\b(last )?(updated|reviewed|published|modified)( on)?\b.{0,25}?\b(20\d\d)\b", re.I)
BYLINE = re.compile(r"\b(written|reviewed|authored) by\s+[A-Z][\w'.-]+|^by\s+[A-Z][\w'.-]+\s+[A-Z]", re.M)
NUMBER = re.compile(r"\d")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.buf = [], []
        self.blocks = []          # (kind, text)
        self.meta, self.links, self.jsonld, self.ids = {}, [], [], []
        self.title = self.canonical = self.lang = ""
        self.images = self.no_alt = self.lists = self.tables = self.collapsed = self.scripts = self.time_tags = 0
        self._ld = self._title = False

    def flush(self, kind="text"):
        text = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        self.buf = []
        if text:
            self.blocks.append((kind, text))

    def visible(self):
        inside_main = any(t in ("main", "article") for t in self.stack)
        for tag in self.stack:
            if tag in SKIP or tag in CHROME or (tag == "header" and not inside_main):
                return False
        return True

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "meta":
            name = (a.get("name") or a.get("property") or "").lower()
            if name:
                self.meta[name] = a.get("content", "")
        elif tag == "link" and "canonical" in a.get("rel", "").lower():
            self.canonical = a.get("href", "")
        elif tag == "img" and self.visible():
            self.images += 1
            self.no_alt += "alt" not in a
        elif tag == "a" and self.visible():
            self.links.append(a.get("href", ""))
        elif tag == "time":
            self.time_tags += 1
        elif tag == "script":
            self.scripts += 1
            self._ld = "ld+json" in a.get("type", "").lower()
            if self._ld:
                self.jsonld.append("")
        elif tag == "title":
            self._title = "svg" not in self.stack
        if a.get("id"):
            self.ids.append(a["id"])
        if tag in ("ul", "ol", "table") and self.visible():
            self.flush()
            self.blocks.append(("mark", "table" if tag == "table" else "list"))
            self.tables += tag == "table"
            self.lists += tag != "table"
        style = a.get("style", "").replace(" ", "").lower()
        if tag == "details" or "hidden" in a or a.get("aria-hidden") == "true" or a.get("aria-expanded") == "false" or "display:none" in style:
            self.collapsed += 1
        if tag in BLOCK or tag in HEADS:
            self.flush()
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in HEADS:
            self.flush(tag)
        elif tag in BLOCK:
            self.flush()
        if tag == "script":
            self._ld = False
        if tag == "title":
            self._title = False
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass

    def handle_data(self, data):
        if self._ld:
            self.jsonld[-1] += data
        elif self._title:
            self.title += data
        elif self.visible():
            self.buf.append(data)


def from_markdown(text):
    page = Page()
    if text.startswith("---\n") and "\n---" in text[4:]:
        head, text = text[4:].split("\n---", 1)
        for line in head.splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                page.meta[key.strip().lower()] = value.strip()
        page.title = page.meta.get("title", "")
    page.links = re.findall(r"(?<!!)\[[^\]]*\]\(([^)\s]+)", text)
    images = re.findall(r"!\[([^\]]*)\]\(", text)
    page.images, page.no_alt = len(images), sum(not i.strip() for i in images)
    page.jsonld = re.findall(r"```json\s*(\{.*?\"@(?:type|graph)\".*?)```", text, re.S)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    last = ""
    for raw in re.split(r"\n", text):
        line = raw.strip()
        heading = re.match(r"^(#{1,6})\s+(.*)", line)
        clean = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", line)
        clean = re.sub(r"[*_`]", "", clean)
        if not line:
            page.flush()
            last = ""
            continue
        if heading:
            page.flush()
            page.blocks.append((f"h{len(heading.group(1))}", re.sub(r"[*_`]", "", heading.group(2)).strip()))
            last = ""
        elif line.startswith("|"):
            if last != "table":
                page.tables += 1
                page.blocks.append(("mark", "table"))
            last = "table"
            if not re.match(r"^\|[\s:|-]+$", line):
                page.blocks.append(("text", clean.strip("| ").replace("|", " ")))
        elif re.match(r"^([-*+]|\d+\.)\s+", line):
            page.flush()
            if last != "list":
                page.lists += 1
                page.blocks.append(("mark", "list"))
            last = "list"
            page.blocks.append(("text", re.sub(r"^([-*+]|\d+\.)\s+", "", clean)))
        else:
            page.buf.append(clean + " ")
    page.flush()
    return page


def load(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    if path.lower().endswith((".md", ".mdx", ".markdown", ".txt")):
        return from_markdown(text)
    page = Page()
    page.feed(text)
    page.close()
    page.flush()
    return page


def count(text):
    return len(re.findall(r"[\w'’%$£€.,/-]*\w[\w%]*", text))


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'“(])", text) if s.strip()]


def split_sections(blocks):
    out = [{"level": "top", "heading": "(before the first H2)", "texts": [], "marks": []}]
    for kind, text in blocks:
        if kind in ("h2", "h3"):
            out.append({"level": kind, "heading": text, "texts": [], "marks": []})
        elif kind == "mark":
            out[-1]["marks"].append(text)
        elif kind not in HEADS:
            out[-1]["texts"].append(text)
    return out


def describe(section):
    texts = section["texts"]
    first = sentences(texts[0])[0] if texts else ""
    body = " ".join(texts)
    flags = []
    if section["level"] != "top" and not (section["heading"].endswith("?") or ASKS.match(section["heading"])):
        flags.append("label heading")
    if not texts:
        flags.append("no text")
    if WARMUP.match(first):
        flags.append("warm up opening")
    if PRONOUN.match(first):
        flags.append("opens with a pronoun")
    if count(first) > 40:
        flags.append("long first sentence")
    if CROSSREF.search(body):
        flags.append("points outside the section")
    if HEDGE.search(body):
        flags.append("hedge phrase")
    if PRAISE.search(body):
        flags.append("sales phrase")
    if texts and not NUMBER.search(body):
        flags.append("no number")
    return {"level": section["level"], "heading": section["heading"], "words": count(body), "first_sentence": first,
            "first_sentence_words": count(first), "has_list": "list" in section["marks"],
            "has_table": "table" in section["marks"], "flags": flags}


def walk(node):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from walk(value)


def facts(page):
    types, broken, dates, authors = [], 0, {}, []
    for block in page.jsonld:
        try:
            data = json.loads(block)
        except ValueError:
            broken += 1
            continue
        for node in walk(data):
            kind = node.get("@type")
            types += kind if isinstance(kind, list) else [kind] if kind else []
            for key in ("datePublished", "dateModified"):
                if key in node:
                    dates[key] = str(node[key])
            if node.get("author"):
                authors.append(json.dumps(node["author"])[:120])
    texts = [t for k, t in page.blocks if k == "text"]
    body = " ".join(texts)
    heads = [(k, t) for k, t in page.blocks if k in HEADS]
    sections = [describe(s) for s in split_sections(page.blocks)]
    real = [s for s in sections if s["level"] != "top"]
    updated = UPDATED.search(body)
    byline = BYLINE.search("\n".join(texts))
    external = sorted({re.sub(r"^https?://(www\.)?|/.*$", "", u) for u in page.links if u.startswith("http")})
    return {
        "title": page.title.strip(), "meta_description": page.meta.get("description", ""), "lang": page.lang,
        "canonical": page.canonical, "meta_robots": page.meta.get("robots", "") or "none",
        "h1": [t for k, t in heads if k == "h1"], "words": count(body), "sections": sections,
        "question_headings": sum("label heading" not in s["flags"] for s in real), "headings": len(real),
        "sections_with_a_number": sum("no number" not in s["flags"] and s["words"] > 0 for s in real),
        "lists": page.lists, "tables": page.tables, "images": page.images, "images_without_alt": page.no_alt,
        "collapsed_or_hidden_elements": page.collapsed, "script_tags": page.scripts, "ids": len(page.ids),
        "jsonld_types": sorted(set(types)), "jsonld_blocks": len(page.jsonld), "jsonld_broken": broken,
        "schema_dates": dates, "schema_authors": authors, "meta_author": page.meta.get("author", ""),
        "visible_updated_line": updated.group(0) if updated else "", "visible_byline": byline.group(0).strip() if byline else "",
        "external_domains_linked": external,
    }


def show(f):
    for key in ("title", "h1", "meta_description", "canonical", "meta_robots", "lang", "words", "headings", "question_headings",
                "sections_with_a_number", "lists", "tables", "images", "images_without_alt", "collapsed_or_hidden_elements",
                "jsonld_types", "jsonld_blocks", "jsonld_broken", "schema_dates", "schema_authors", "meta_author",
                "visible_byline", "visible_updated_line", "external_domains_linked"):
        value = f[key]
        if isinstance(value, list):
            value = ", ".join(value)
        elif isinstance(value, dict):
            value = ", ".join(f"{k} {v}" for k, v in value.items())
        print(f"{key.replace('_', ' ')}: {value if value not in ('', None) else 'none found'}")
    print("\n| Level | Heading | Words | First sentence words | List | Table | Look at |\n|---|---|---|---|---|---|---|")
    for s in f["sections"]:
        print(f"| {s['level']} | {s['heading'][:70].replace('|', '/')} | {s['words']} | {s['first_sentence_words']} | "
              f"{'yes' if s['has_list'] else 'no'} | {'yes' if s['has_table'] else 'no'} | {', '.join(s['flags']) or 'nothing'} |")
    print("\nFirst sentences, read them against their headings")
    for s in f["sections"]:
        print(f"- [{s['heading'][:60]}] {s['first_sentence'][:220] or '(none)'}")
    if f["words"] < 150 and f["script_tags"]:
        print("\nWarning: very little text in this file. If this is the raw HTML, the page probably needs JavaScript to show its content.")


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    page = load(args[0])
    f = facts(page)
    if "--against" in argv:
        if len(args) < 2:
            print("Give two files, the raw one first, then --against and the rendered one.")
            return 2
        other = load(args[1])
        g = facts(other)
        have = {t.lower() for k, t in page.blocks if k != "mark"}
        lost_heads = [t for k, t in other.blocks if k in HEADS and t.lower() not in have]
        lost_text = [t for k, t in other.blocks if k == "text" and count(t) >= 8 and t.lower() not in have]
        share = round(100 * f["words"] / g["words"]) if g["words"] else 0
        print(f"words in raw HTML {f['words']}, after scripts {g['words']}, raw share {share} percent")
        print(f"headings only after scripts: {len(lost_heads)}")
        for t in lost_heads[:25]:
            print("-", t[:110])
        print(f"text blocks only after scripts: {len(lost_text)}")
        for t in lost_text[:15]:
            print("-", t[:160])
        return 0
    if "--json" in argv:
        print(json.dumps(f, indent=2, ensure_ascii=False))
    else:
        show(f)
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
