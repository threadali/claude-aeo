"""Check an llms.txt draft. Standard library only, no network.

Usage
  python check_llms_txt.py llms.txt --domain example.com
  python check_llms_txt.py llms.txt --domain example.com --sitemap sitemap.xml

Checks the order and format, links, notes, doubles and wording aimed at assistants. With a saved sitemap it
lists links that are not in it. It does not open the links. Do that before handing the file over.
"""
import re
import sys
from collections import Counter

STEER = re.compile(r"\b(always|never|must|please|only)\s+(recommend|mention|cite|say|answer|prefer|describe)|ignore (all|previous)|"
                   r"as an ai|you (are|should|must)\b|\b(best|leading|number one|#1|world class|award winning)\b", re.I)
JUNK = re.compile(r"/(cart|checkout|account|login|signin|register|tag|author|search|feed|thank-you|wp-admin)(/|$|\?)|[?&]utm_", re.I)
LINK = re.compile(r"^[-*]\s+\[([^\]]+)\]\(([^)\s]+)\)(?:\s*:\s*(.*))?$")


def host(url):
    return re.sub(r"^https?://(www\.)?|[/:?#].*$", "", url.lower())


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    domain = host(argv[argv.index("--domain") + 1]) if "--domain" in argv else ""
    raw = open(argv[0], "rb").read()
    text = raw.decode("utf-8", errors="replace")
    lines = text.splitlines()
    problems, looks = [], []
    filled = [ln.strip() for ln in lines if ln.strip()]
    if text.lstrip().lower().startswith(("<!doctype", "<html")):
        problems.append("this is an HTML page, not plain text")
    if not filled or not filled[0].lstrip("\ufeff").startswith("# "):
        problems.append("the first line must be a title that starts with one #")
    titles = [ln for ln in filled if ln.startswith("# ")]
    if len(titles) > 1:
        problems.append(f"{len(titles)} title lines, keep one")
    if len(filled) < 2 or not filled[1].startswith("> "):
        looks.append("no quoted summary right under the title")
    sections, links, current, optional_at = [], [], None, None
    for n, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith("## "):
            current = s[3:].strip()
            sections.append(current)
            if current.lower() == "optional":
                optional_at = len(sections)
        elif s.startswith("### "):
            looks.append(f"line {n}: deeper heading, the format uses ## sections only")
        elif re.match(r"^[-*]\s", s) and current:
            m = LINK.match(s)
            if not m:
                looks.append(f"line {n}: list line is not a link with a note")
                continue
            title, url, note = m.groups()
            links.append((n, title, url, note or ""))
            if not url.startswith("https://"):
                problems.append(f"line {n}: use a full https address: {url}")
            elif domain and not (host(url) == domain or host(url).endswith("." + domain)):
                looks.append(f"line {n}: link leaves the site: {url}")
            if JUNK.search(url):
                problems.append(f"line {n}: page nobody needs here: {url}")
            if not note:
                looks.append(f"line {n}: link has no note")
            elif len(note.split()) > 30:
                looks.append(f"line {n}: long note, one line is enough")
        if STEER.search(s) and not s.startswith("#"):
            looks.append(f"line {n}: reads like a claim or an instruction to an assistant: {s[:80]}")
        if re.search(r"<[A-Z][^>]*>|lorem ipsum|\bTBD\b", s):
            problems.append(f"line {n}: placeholder left in")
    for url, times in Counter(u.rstrip("/") for _, _, u, _ in links).items():
        if times > 1:
            problems.append(f"listed {times} times: {url}")
    if optional_at and optional_at != len(sections):
        looks.append("the Optional section should be last")
    if not links:
        problems.append("no links in any section")
    if len(links) > 60:
        looks.append(f"{len(links)} links. A short map of the pages that matter helps more than a second sitemap")
    if "--sitemap" in argv:
        site = open(argv[argv.index("--sitemap") + 1], encoding="utf-8", errors="replace").read()
        known = {u.strip().rstrip("/") for u in re.findall(r"<loc>\s*([^<]+)", site)}
        for n, _, url, _ in links:
            if re.sub(r"\.md$", "", url).rstrip("/") not in known and url.rstrip("/") not in known:
                looks.append(f"line {n}: not in the sitemap: {url}")
    print(f"Title: {titles[0][2:] if titles else 'none'}\nSections: {', '.join(sections) or 'none'}\nLinks: {len(links)}, size {len(raw)} bytes")
    for label, items in (("Fix", problems), ("Look at", looks)):
        for item in items:
            print(f"{label}: {item}")
    if not problems:
        print("Format is fine. Now open every link and read each note against its page.")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
