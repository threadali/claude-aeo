"""Check a fan-out map saved as CSV. Standard library only.

Usage
  python fanout_check.py map.csv
  python fanout_check.py --template > map.csv

Counts directions, source tags and decisions, points at rows whose wording is close, lists empty cells
and adds up weighted coverage from the covered column (full, partial or no) that a person filled in.
It does not decide what a question means or whether a page answers it.
"""
import csv
import re
import sys
from collections import Counter

COLUMNS = ["id", "sub_question", "direction", "stage", "persona", "source", "weight", "who_answers_now", "gap",
           "fact_we_add", "decision", "page", "covered"]
DIRECTIONS = ["meaning", "conditions", "comparison", "constraints", "steps"]
SOURCES = ["seen", "search", "buyer", "reasoned"]
NEEDED = ["sub_question", "direction", "stage", "source", "weight", "gap", "decision"]
STOP = set("a an the is are do does i my of to in for and or it on with can what how when which who why will be should if".split())


def terms(text):
    return {w.rstrip("s") for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP}


def main(argv):
    if "--template" in argv:
        print(",".join(COLUMNS))
        return 0
    if not argv:
        print(__doc__)
        return 2
    with open(argv[0], encoding="utf-8-sig", newline="") as handle:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(handle)]
    if not rows:
        print("The file has no rows.")
        return 1
    for i, row in enumerate(rows, 1):
        row.setdefault("id", "")
        row["id"] = row["id"] or str(i)
    print(f"Sub questions: {len(rows)}")
    ways = Counter(r.get("direction", "").lower() for r in rows)
    print("Directions:", ", ".join(f"{d} {ways[d]}" for d in DIRECTIONS))
    for name in ways:
        if name not in DIRECTIONS:
            print(f"  unknown direction '{name}' on {ways[name]} row(s)")
    missing = [d for d in DIRECTIONS if not ways[d]]
    if missing:
        print("  nothing in:", ", ".join(missing), "(add rows or write why)")
    tags = Counter(r.get("source", "").lower().split(" ")[0] for r in rows)
    backed = sum(tags[t] for t in SOURCES[:3])
    print("Sources:", ", ".join(f"{t} {tags[t]}" for t in SOURCES), f"| backed by evidence {round(100 * backed / len(rows))} percent")
    print("Gaps:", ", ".join(f"{k or 'empty'} {v}" for k, v in Counter(r.get("gap", "").lower() for r in rows).items()))
    print("Decisions:", ", ".join(f"{k or 'empty'} {v}" for k, v in
                                  Counter(r.get("decision", "").lower().split(",")[0] for r in rows).items()))
    kept = [r for r in rows if r.get("decision", "").lower().startswith(("keep", "faq"))]
    for page, items in sorted(Counter(r.get("page", "") or "(no page named)" for r in kept).items()):
        stages = sorted({r.get("stage", "").lower() for r in kept if (r.get("page", "") or "(no page named)") == page})
        print(f"Page {page}: {items} rows, stages {', '.join(stages)}" + (" (mixed stages, check the page decision)" if len(stages) > 1 else ""))
    empty = [(r["id"], c) for r in rows for c in NEEDED if not r.get(c)]
    for rid, col in empty:
        print(f"Empty cell: row {rid}, {col}")
    for r in rows:
        if " and " in r.get("sub_question", "").lower() and r["sub_question"].count("?") > 1:
            print(f"Two questions in one: row {r['id']}")
    for i, a in enumerate(rows):
        for b in rows[i + 1:]:
            x, y = terms(a.get("sub_question", "")), terms(b.get("sub_question", ""))
            if x and y and len(x & y) / len(x | y) >= 0.6:
                print(f"Close wording, read both: rows {a['id']} and {b['id']}")
    judged = [r for r in kept if r.get("covered", "").lower() in ("full", "partial", "no")]
    if judged:
        value = {"full": 1.0, "partial": 0.5, "no": 0.0}

        def weight(r):
            return int(r["weight"]) if r.get("weight", "").isdigit() else 1

        total = sum(weight(r) for r in judged)
        got = sum(weight(r) * value[r["covered"].lower()] for r in judged)
        print(f"Weighted coverage: {round(100 * got / total)} percent of {len(judged)} judged rows ({len(kept) - len(judged)} kept rows not judged)")
        for r in judged:
            if weight(r) == 3 and r["covered"].lower() != "full":
                print(f"Weight 3 and not fully covered: row {r['id']} {r['sub_question']}")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
