"""Turn a mention log into a gap list. Standard library only.

Usage
  python mention_gap.py --template > mentions.csv
  python mention_gap.py mentions.csv --own "Our Brand"

One row per brand and page where it is named outside its own site. A gap is a site that names a competitor
and never names us. Sites that AI answers cite (cited_by_ai yes) come first.
"""
import csv
import re
import sys
from collections import Counter, defaultdict

COLUMNS = ["brand", "page_url", "type", "described_as", "sentiment", "date", "links_to_site", "cited_by_ai", "entry_effort", "notes"]
EFFORT = {"easy": 0, "medium": 1, "hard": 2}


def host(url):
    return re.sub(r"^(https?://)?(www\.)?|[/?#].*$", "", url.strip().lower())


def main(argv):
    if "--template" in argv:
        print(",".join(COLUMNS))
        return 0
    if not argv or "--own" not in argv:
        print(__doc__)
        return 2
    own = argv[argv.index("--own") + 1].strip().lower()
    with open(argv[0], encoding="utf-8-sig", newline="") as handle:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(handle)]
    rows = [r for r in rows if r.get("brand") and r.get("page_url")]
    sites = defaultdict(list)
    for r in rows:
        sites[host(r["page_url"])].append(r)
    print("| Brand | Mentions | Sites | Types | In the newest year logged |\n|---|---|---|---|---|")
    years = [m.group(0) for r in rows for m in [re.search(r"20\d\d", r.get("date", ""))] if m]
    newest = max(years, default="")
    by_brand = defaultdict(list)
    for r in rows:
        by_brand[r["brand"].lower()].append(r)
    for brand, items in sorted(by_brand.items(), key=lambda x: -len(x[1])):
        kinds = Counter(r.get("type", "").lower() or "no type" for r in items)
        fresh = sum(newest in r.get("date", "") for r in items) if newest else 0
        print(f"| {brand}{' (us)' if brand == own else ''} | {len(items)} | {len({host(r['page_url']) for r in items})} | "
              f"{', '.join(f'{k} {v}' for k, v in kinds.most_common())} | {f'{fresh} in {newest}' if newest else 'no dates'} |")
    gaps = []
    for site, items in sites.items():
        if own in {r["brand"].lower() for r in items}:
            continue
        cited = any(r.get("cited_by_ai", "").lower() in ("yes", "y", "true", "1") for r in items)
        effort = min((EFFORT.get(r.get("entry_effort", "").lower(), 1) for r in items))
        gaps.append((not cited, effort, -len({r["brand"].lower() for r in items}), site, items, cited))
    gaps.sort(key=lambda g: g[:4])
    print(f"\nSites that name a competitor and not us: {len(gaps)}\n\n| Site | Cited by AI | Entry | Type | Brands named |\n|---|---|---|---|---|")
    for _, effort, _, site, items, cited in gaps:
        print(f"| {site} | {'yes' if cited else 'no or not checked'} | {[k for k, v in EFFORT.items() if v == effort][0]} | "
              f"{', '.join(sorted({r.get('type', '') or 'no type' for r in items}))} | {', '.join(sorted({r['brand'] for r in items}))} |")
    ours = by_brand.get(own, [])
    if not ours:
        print("\nNo mention of us in the log.")
    for r in ours:
        if r.get("sentiment", "").lower() == "negative" or r.get("notes", "").lower().startswith("wrong"):
            print(f"Handle first: {r['page_url']} | {r.get('described_as', '')} | {r.get('notes', '')}")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
