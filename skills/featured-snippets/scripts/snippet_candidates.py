"""List snippet candidates from a Search Console export. Standard library only.

Usage
  python snippet_candidates.py Queries.csv
  python snippet_candidates.py Queries.csv --min-impressions 50 --brand "name one;name two"

Reads the queries export (Top queries or Query, Clicks, Impressions, CTR, Position), keeps queries on the
first page, and guesses the answer shape from the wording. The export cannot show whether a snippet or an
AI Overview is live. Search each candidate and read the result before choosing.
"""
import csv
import re
import sys

SHAPES = [
    ("numbered steps", r"^(how (to|do i|do you|can i)|steps? (to|for)|ways? to)\b|\b(instructions|step by step)\b"),
    ("table", r"\b(vs|versus|compared|difference between|price|prices|cost|costs|sizes?|chart|conversion|rates?|dimensions)\b"),
    ("bulleted list", r"\b(types? of|examples? of|kinds? of|list of|ideas|symptoms|signs of|checklist|best)\b|^what (to|do i need)\b"),
    ("paragraph", r"^(what|why|who|when|where|is|are|can|does|do|should|will|which|how (long|much|many|often|far|big|old))\b|\b(meaning|definition)\b"),
]


def number(value):
    value = re.sub(r"[^\d.]", "", value or "")
    return float(value) if value else 0.0


def shape(query):
    if re.match(r"^how (long|much|many|often|far|big|old)\b", query):
        return "table" if re.search(r"\b(cost|price)", query) else "paragraph"
    return next((name for name, pattern in SHAPES if re.search(pattern, query)), "")


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    least = float(argv[argv.index("--min-impressions") + 1]) if "--min-impressions" in argv else 20
    brands = [b.strip().lower() for b in argv[argv.index("--brand") + 1].split(";") if b.strip()] if "--brand" in argv else []
    with open(argv[0], encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        names = {n.lower().strip(): n for n in reader.fieldnames or []}
        query = next((names[n] for n in ("top queries", "query", "queries") if n in names), None)
        if not query or "position" not in names or "impressions" not in names:
            print("Need query, impressions and position columns. Found:", ", ".join(names))
            return 1
        rows = [(r[query].strip().lower(), number(r[names["impressions"]]), number(r.get(names.get("clicks", ""), "")),
                 number(r[names["position"]])) for r in reader if r.get(query)]
    keep = [(q, i, c, p, shape(q)) for q, i, c, p in rows
            if 1 <= p <= 10.5 and i >= least and shape(q) and not any(b in q for b in brands)]
    keep.sort(key=lambda r: (r[3] > 5.5, -r[1]))
    print(f"Queries read {len(rows)}, candidates {len(keep)}\n")
    print("| Query | Position | Impressions | Clicks | Likely shape | Live result |\n|---|---|---|---|---|---|")
    for q, i, c, p, s in keep[:60]:
        print(f"| {q} | {p:.1f} | {i:g} | {c:g} | {s} | not checked |")
    near = sum(1 for q, i, c, p in rows if 10.5 < p <= 20 and i >= least and shape(q))
    print(f"\n{near} more question queries sit on the second page. They need ranking work before snippet work.")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
