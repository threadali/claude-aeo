"""Check FAQ answers in a Markdown or HTML file. Standard library only, no network.

Usage
  python faq_check.py faq.md
  python faq_check.py page.html          also compares visible answers with FAQPage markup in the page

In Markdown, each question is a heading or a bold line ending in a question mark. In HTML, a heading,
summary, button or dt ending in a question mark. The script counts and points. It does not give the score.
"""
import html
import json
import re
import sys

LONG_WORDS, LONG_SENTENCES = 80, 4
CROSS = re.compile(r"\b(as (mentioned|noted|discussed|explained)|see (above|below)|above|below|earlier|previous(ly)?)\b", re.I)
SALES = re.compile(r"\b(best in class|world class|expert team|get in touch|contact us|call us|leading|award winning|hassle free|"
                   r"state of the art|finance options|look no further)\b", re.I)
DODGE = re.compile(r"^(it|that|this)?\s*(all\s+)?(really\s+)?(depends|varies)\b", re.I)
PRONOUN = re.compile(r"^(it|they|this|these|that|those)\b", re.I)
LIMIT = re.compile(r"\b(unless|except|only (if|when|for)|not (if|when|for|suitable|every)|does not apply|doesn't apply|however|"
                   r"but|without|if|until)\b", re.I)


def plain(text):
    text = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", text)
    text = html.unescape(re.sub(r"(?s)<[^>]+>", " ", text))
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"\s+", " ", re.sub(r"[*_`]", "", text)).strip()


def from_markdown(text):
    pairs, question, answer = [], None, []
    for line in text.splitlines() + ["# end"]:
        clean = line.strip()
        head = re.match(r"^#{1,6}\s+(.*)", clean) or re.match(r"^\*\*(.+\?)\*\*$", clean)
        inline = re.match(r"^\*\*(.+?\?)\*\*\s+(\S.*)$", clean)
        if head or inline:
            if question:
                pairs.append((question, plain(" ".join(answer))))
            title = plain((inline or head).group(1))
            question = title if title.endswith("?") else None
            answer = [inline.group(2)] if inline else []
        elif question and clean and not clean.startswith("|"):
            answer.append(re.sub(r"^([-*+]|\d+\.)\s+", "", clean))
    return pairs


def from_html(text):
    text = re.sub(r"(?is)<(script|style|nav|footer)\b.*?</\1>", " ", text)
    pattern = re.compile(r"(?is)<(h[2-6]|summary|dt|button)\b[^>]*>(.*?)</\1>")
    marks = [(m.start(), m.end(), plain(m.group(2))) for m in pattern.finditer(text)]
    pairs = []
    for i, (_, end, title) in enumerate(marks):
        if title.endswith("?"):
            stop = next((s for s, _, t in marks[i + 1:] if t != title), len(text))
            answer = plain(text[end:stop])
            if answer.startswith(title):
                answer = answer[len(title):].strip()
            if answer and (not pairs or pairs[-1][0] != title):
                pairs.append((title, answer))
    return pairs


def markup(text):
    found = {}
    for block in re.findall(r"(?is)<script[^>]*ld\+json[^>]*>(.*?)</script>", text):
        try:
            stack = [json.loads(block)]
        except ValueError:
            print("Markup: one JSON-LD block does not parse")
            continue
        while stack:
            node = stack.pop()
            if isinstance(node, list):
                stack += node
            elif isinstance(node, dict):
                if node.get("@type") == "Question":
                    answer = node.get("acceptedAnswer") or {}
                    answer = answer[0] if isinstance(answer, list) and answer else answer
                    found[plain(node.get("name", ""))] = plain(answer.get("text", "") if isinstance(answer, dict) else "")
                stack += list(node.values())
    return found


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    text = open(argv[0], encoding="utf-8", errors="replace").read()
    is_html = argv[0].lower().endswith((".html", ".htm"))
    pairs = from_html(text) if is_html else from_markdown(text)
    if not pairs:
        print("No questions found.")
        return 1
    print(f"Questions: {len(pairs)}\n\n| Question | Words | Sentences | Look at |\n|---|---|---|---|")
    for question, answer in pairs:
        parts = [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'])", answer) if s]
        words = len(re.findall(r"\S+", answer))
        flags = []
        if re.search(r"\band (how|what|when|why|where|who|which|can|is|are|do|does)\b", question, re.I):
            flags.append("two questions")
        if DODGE.match(answer):
            flags.append("opens with it depends")
        if PRONOUN.match(answer) and not DODGE.match(answer):
            flags.append("opens with a pronoun")
        if CROSS.search(answer):
            flags.append("points elsewhere")
        if SALES.search(answer):
            flags.append("sales phrase")
        if len(parts) > LONG_SENTENCES or words > LONG_WORDS:
            flags.append("long, check for two topics")
        if words < 15:
            flags.append("very short, mechanism missing")
        if not LIMIT.search(answer):
            flags.append("no limit found, read for one")
        if answer.count(",") >= 4 and len(parts) <= 3:
            flags.append("possible feature list")
        print(f"| {question.replace('|', '/')} | {words} | {len(parts)} | {', '.join(flags) or 'nothing'} |")
    if is_html:
        marked = markup(text)
        shown = dict(pairs)
        print(f"\nQuestions in FAQ markup: {len(marked)}")
        for q, a in marked.items():
            if q not in shown:
                print("Marked up, not found on the page:", q)
            elif a and a not in shown[q]:
                print("Text differs from the page:", q)
        for q in shown:
            if marked and q not in marked:
                print("On the page, not marked up:", q)
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
