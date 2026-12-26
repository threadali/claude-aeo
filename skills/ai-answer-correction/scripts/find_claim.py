"""Find every place a wrong claim still lives in a folder of site files. Standard library only, no network.

Usage
  python find_claim.py <folder or file> "$29" "29 dollars" "29 USD"
  python find_claim.py site-export --regex "\\$\\s?29(\\.00)?\\b"

Point it at a site export, a repo or a folder of saved pages. It reads html, md, txt, json, csv, xml, yml and
similar text files, and says whether each hit is visible text, markup, meta, alt text or something else.
PDFs, images and office files are listed as not read, because they often hold the oldest copy.
"""
import html
import os
import re
import sys

TEXT = {".html", ".htm", ".md", ".mdx", ".txt", ".json", ".csv", ".xml", ".yml", ".yaml", ".php", ".js", ".ts", ".tsx",
        ".jsx", ".vue", ".svelte", ".astro", ".liquid", ".twig", ".njk"}
UNREAD = {".pdf", ".docx", ".doc", ".pptx", ".xlsx", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
SKIP = {".git", "node_modules", "vendor", "dist", ".next", "__pycache__"}


def place(text, at, suffix):
    if suffix not in (".html", ".htm", ".php", ".liquid", ".twig", ".njk"):
        return "text file"
    before = text[:at]
    if before.rfind("<script") > before.rfind("</script"):
        opening = before[before.rfind("<script"):][:200].lower()
        return "JSON-LD markup" if "ld+json" in opening else "script"
    if before.rfind("<!--") > before.rfind("-->"):
        return "HTML comment"
    if before.rfind("<") > before.rfind(">"):
        tag = before[before.rfind("<"):].lower()
        return "meta tag" if tag.startswith("<meta") else "alt text" if tag.startswith("<img") else "attribute"
    if before.lower().rfind("<title") > before.lower().rfind("</title"):
        return "title tag"
    return "visible or folded text"


def main(argv):
    regex = "--regex" in argv
    args = [a for a in argv if a != "--regex"]
    if len(args) < 2:
        print(__doc__)
        return 2
    root = args[0]
    wanted = [re.compile(a if regex else re.sub(r"(\\ )+", r"\\s+", re.escape(a)), re.I) for a in args[1:]]
    files = [root] if os.path.isfile(root) else [
        os.path.join(folder, name) for folder, dirs, names in os.walk(root)
        if not dirs.__setitem__(slice(None), [d for d in dirs if d not in SKIP]) for name in names]
    hits, read, unread = 0, 0, []
    for path in sorted(files):
        name = os.path.basename(path).lower()
        suffix = os.path.splitext(name)[1]
        if name.startswith(".env"):
            continue
        if suffix in UNREAD:
            unread.append(path)
        if suffix not in TEXT:
            continue
        text = html.unescape(open(path, encoding="utf-8", errors="replace").read())
        read += 1
        for pattern in wanted:
            for m in pattern.finditer(text):
                hits += 1
                line = text.count("\n", 0, m.start()) + 1
                around = re.sub(r"\s+", " ", re.sub(r"<[^>]*>?", " ", text[max(0, m.start() - 60):m.end() + 60])).strip()
                print(f"- {os.path.relpath(path, root) if os.path.isdir(root) else name}:{line} | {place(text, m.start(), suffix)} | {around}")
    print(f"\nFiles read {read}, places found {hits}")
    if unread:
        print(f"Not read, open these by hand ({len(unread)}):")
        for path in unread[:30]:
            print("-", os.path.relpath(path, root) if os.path.isdir(root) else path)
    print("Read each hit before changing it. An old figure can be right in a dated news post.")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
