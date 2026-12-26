"""Compare every place the brand is described with the approved facts. Standard library only.

Usage
  python entity_consistency.py --template > surfaces.csv
  python entity_consistency.py surfaces.csv

The row whose surface is "approved" holds the right facts. Every other row is one surface as it reads today.
Leave a cell empty when the surface does not show that fact. Formatting differences in phones, addresses and
web links are ignored. Descriptions are listed for reading, because only a person can say if two agree.
"""
import csv
import re
import sys
from collections import defaultdict

COLUMNS = ["surface", "url", "controlled_by_us", "name", "category", "description", "address", "phone", "email",
           "website", "founded", "founder", "checked_on"]
FACTS = ["name", "category", "address", "phone", "email", "website", "founded", "founder"]
SHORT = {"street": "st", "road": "rd", "avenue": "ave", "suite": "ste", "floor": "fl", "drive": "dr", "lane": "ln",
         "boulevard": "blvd", "limited": "ltd", "incorporated": "inc"}


def tidy(field, value):
    value = value.strip().lower()
    if field == "phone":
        return re.sub(r"\D", "", value)[-9:]
    if field == "website":
        return re.sub(r"^(https?://)?(www\.)?|[/?#].*$", "", value)
    return " ".join(SHORT.get(w, w) for w in re.findall(r"[\w@.+&-]+", value.replace(".", "" if field != "email" else ".")))


def main(argv):
    if "--template" in argv:
        print(",".join(COLUMNS))
        return 0
    if not argv:
        print(__doc__)
        return 2
    with open(argv[0], encoding="utf-8-sig", newline="") as handle:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(handle)]
    right = next((r for r in rows if r.get("surface", "").lower() == "approved"), None)
    if not right:
        print("Add one row with the surface 'approved' that holds the facts the owner confirmed.")
        return 1
    others = [r for r in rows if r is not right and r.get("surface")]
    print("| Surface | Ours to edit | Field | Reads now | Should read |\n|---|---|---|---|---|")
    variants, wrong, compared = defaultdict(lambda: defaultdict(list)), 0, 0
    for r in others:
        for field in FACTS:
            now, good = r.get(field, ""), right.get(field, "")
            if not now or not good:
                continue
            compared += 1
            variants[field][now].append(r["surface"])
            if tidy(field, now) != tidy(field, good):
                wrong += 1
                print(f"| {r['surface']} | {r.get('controlled_by_us') or 'unknown'} | {field} | {now} | {good} |")
    print(f"\nFacts compared {compared}, different {wrong}, surfaces {len(others)}")
    if compared:
        print(f"Consistency {round(100 * (compared - wrong) / compared)} percent")
    blank = [f for f in FACTS + ["description"] if not right.get(f)]
    if blank:
        print("Approved row is empty for:", ", ".join(blank))
    for field, seen in variants.items():
        if len({tidy(field, v) for v in seen}) > 1:
            print(f"Versions of {field}: " + "; ".join(f"{v} ({len(s)})" for v, s in seen.items()))
    print("\nDescriptions, read each against the approved one")
    print("- approved |", right.get("description") or "(none)")
    for r in others:
        if r.get("description"):
            print(f"- {r['surface']} | {r['description']}")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
