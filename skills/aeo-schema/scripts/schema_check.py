"""Check the JSON-LD in saved pages. Standard library only, no network.

Usage
  python schema_check.py page.html [more.html ...]
  python schema_check.py block.json

Per page it checks that blocks parse, lists nodes, follows @id links, looks for fields each type needs,
compares dates and FAQ text with the visible page, and flags leftovers and ratings to verify.
Across pages it checks that the Organization is one entity with one @id.
It does not replace the Schema.org validator or Google's Rich Results Test.
"""
import html
import json
import re
import sys
from collections import defaultdict

FIELDS = {
    "Organization": ["name", "url", "logo", "description", "sameAs"],
    "Person": ["name", "url", "jobTitle", "worksFor", "sameAs"],
    "Article": ["headline", "author", "publisher", "datePublished", "dateModified"],
    "WebSite": ["name", "url", "publisher"],
    "Product": ["name", "brand", "description"],
    "Offer": ["price", "priceCurrency", "availability"],
    "Question": ["name", "acceptedAnswer"],
    "Dataset": ["name", "description", "creator", "temporalCoverage", "url"],
    "SoftwareApplication": ["name", "applicationCategory", "offers"],
    "Service": ["name", "provider", "areaServed"],
}
ORGS = {"Organization", "Corporation", "LocalBusiness", "OnlineStore", "OnlineBusiness", "ProfessionalService", "NGO",
        "NewsMediaOrganization", "EducationalOrganization", "MedicalBusiness", "Restaurant", "Store"}
ARTICLES = {"Article", "BlogPosting", "NewsArticle", "TechArticle"}
LEFTOVER = re.compile(r"<[a-z][^>]*>|lorem ipsum|\bTBD\b|\bTODO\b|localhost|staging\.|example\.(com|org)|\[[a-z ]+needed\]", re.I)


def squash(text):
    text = re.sub(r"(?s)<[^>]+>", " ", html.unescape(str(text)))
    text = text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", text).strip().lower()


def types(node):
    kind = node.get("@type", [])
    return [str(k).split("/")[-1] for k in (kind if isinstance(kind, list) else [kind])]


def walk(node, path=""):
    if isinstance(node, dict):
        yield node, path
        for key, value in node.items():
            yield from walk(value, f"{path}.{key}" if path else key)
    elif isinstance(node, list):
        for value in node:
            yield from walk(value, path)


def check(path, organisations):
    text = open(path, encoding="utf-8", errors="replace").read()
    is_page = "<" in text[:200] and not text.lstrip().startswith(("{", "["))
    blocks = re.findall(r"(?is)<script[^>]*ld\+json[^>]*>(.*?)</script>", text) if is_page else [text]
    seen = squash(re.sub(r"(?is)<(script|style|noscript|template)\b.*?</\1>", " ", text)) if is_page else ""
    print(f"\n## {path}\nBlocks: {len(blocks)}")
    nodes, errors, looks = [], [], []
    for i, block in enumerate(blocks, 1):
        try:
            data = json.loads(block)
        except ValueError as error:
            errors.append(f"block {i} does not parse: {error}")
            continue
        if "@context" not in (data if isinstance(data, dict) else data[0] if data else {}):
            errors.append(f"block {i} has no @context")
        nodes += list(walk(data))
    defined = {n["@id"] for n, _ in nodes if "@id" in n and len(n) > 1}
    print("Types:", ", ".join(sorted({t for n, _ in nodes for t in types(n)})) or "none")
    faq_pages = 0
    for node, where in nodes:
        kinds = types(node)
        if set(node) == {"@id"} and node["@id"] not in defined:
            looks.append(f"{where} points to {node['@id']}, not defined on this page. Fine only if that address defines it")
        for kind in kinds:
            faq_pages += kind == "FAQPage"
            group = "Organization" if kind in ORGS else "Article" if kind in ARTICLES else kind
            gaps = [f for f in FIELDS.get(group, []) if not node.get(f)]
            if gaps and len(node) > 2:
                looks.append(f"{kind} '{node.get('name') or node.get('headline') or node.get('@id', '')}' has no {', '.join(gaps)}")
            if kind in ORGS and len(node) > 2:
                organisations[(node.get("@id", "no @id"), node.get("name", ""))].append(path)
            if kind in ("AggregateRating", "Review"):
                looks.append(f"{kind} at {where or 'top'}. Confirm real customers wrote it and the page shows it")
        for key in ("datePublished", "dateModified"):
            if node.get(key) and not re.match(r"^\d{4}-\d\d-\d\d", str(node[key])):
                errors.append(f"{key} is '{node[key]}', use YYYY-MM-DD")
        if node.get("datePublished") and node.get("dateModified") and str(node["dateModified"])[:10] < str(node["datePublished"])[:10]:
            errors.append("dateModified is before datePublished")
        links = node.get("sameAs") or []
        for link in links if isinstance(links, list) else [links]:
            if not str(link).startswith("http"):
                errors.append(f"sameAs value is not a full address: {link}")
        for key, value in node.items():
            if isinstance(value, str) and LEFTOVER.search(value) and not (key == "text" and "<" in value):
                errors.append(f"leftover text in {key}: {value[:60]}")
            if isinstance(value, str) and value.startswith("http://") and key != "@context":
                looks.append(f"{key} uses http, not https: {value[:80]}")
        if "Question" in kinds and is_page:
            answer = node.get("acceptedAnswer") or {}
            answer = answer.get("text", "") if isinstance(answer, dict) else ""
            if squash(node.get("name", "")) not in seen:
                errors.append(f"question not found on the page: {node.get('name', '')[:80]}")
            elif squash(answer) not in seen:
                errors.append(f"answer text differs from the page: {node.get('name', '')[:80]}")
        if set(kinds) & ARTICLES and is_page and node.get("headline") and squash(node["headline"]) not in seen:
            looks.append(f"headline is not visible on the page: {node['headline'][:80]}")
    if faq_pages > 1:
        errors.append(f"{faq_pages} FAQPage nodes on one page, keep one")
    for label, items in (("Error", errors), ("Look at", looks)):
        for item in dict.fromkeys(items):
            print(f"{label}: {item}")
    if not errors:
        print("No errors found by this script.")
    return len(errors)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    organisations = defaultdict(list)
    failed = sum(check(path, organisations) for path in argv)
    if len(argv) > 1:
        print("\n## Across pages")
        for (ident, name), paths in organisations.items():
            print(f"Organization {name or '(no name)'} {ident}: {len(set(paths))} page(s)")
        if len(organisations) > 1:
            print("Look at: more than one Organization identity. Keep one @id and one name unless these are different companies.")
    print(f"\nErrors: {failed}")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
