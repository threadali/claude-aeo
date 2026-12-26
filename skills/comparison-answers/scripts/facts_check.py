"""Check the fact sheet behind a comparison page. Standard library only, no network.

Usage
  python facts_check.py --template > facts.csv
  python facts_check.py facts.csv --own "Our Product" [--max-age 90] [--table]

One row per option and attribute. Status is confirmed, not confirmed or owner said.
Flags missing cells, competitor facts without a source or date, old checks and one sided winners.
--table prints the comparison table with unconfirmed cells marked.
"""
import csv
import sys
from collections import Counter
from datetime import date, datetime

COLUMNS = ["option", "attribute", "value", "source_url", "source_type", "checked_on", "status", "better_for"]


def main(argv):
    if "--template" in argv:
        print(",".join(COLUMNS))
        return 0
    if not argv or "--own" not in argv:
        print(__doc__)
        return 2
    own = argv[argv.index("--own") + 1].strip().lower()
    limit = int(argv[argv.index("--max-age") + 1]) if "--max-age" in argv else 90
    with open(argv[0], encoding="utf-8-sig", newline="") as handle:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(handle)]
    options = list(dict.fromkeys(r["option"] for r in rows if r.get("option")))
    attributes = list(dict.fromkeys(r["attribute"] for r in rows if r.get("attribute")))
    cells = {(r["option"], r["attribute"]): r for r in rows if r.get("option")}
    if own not in [o.lower() for o in options]:
        print(f"'{own}' is not an option in the file. Options: {', '.join(options)}")
    problems = []
    for o in options:
        for a in attributes:
            r = cells.get((o, a))
            where = f"{o}, {a}"
            if not r or not r.get("value"):
                problems.append(f"{where}: empty cell")
                continue
            if o.lower() != own:
                if not r.get("source_url"):
                    problems.append(f"{where}: competitor fact with no source, leave out or mark not confirmed")
                elif r.get("status", "").lower() != "confirmed":
                    problems.append(f"{where}: not confirmed")
            seen = r.get("checked_on", "")
            try:
                age = (date.today() - datetime.strptime(seen, "%Y-%m-%d").date()).days
                if age > limit:
                    problems.append(f"{where}: checked {age} days ago")
                elif age < 0:
                    problems.append(f"{where}: check date is in the future")
            except ValueError:
                problems.append(f"{where}: no check date as YYYY-MM-DD")
    print(f"Options {len(options)}, attributes {len(attributes)}, cells to fix {len({p.split(':')[0] for p in problems})}")
    for p in problems:
        print("-", p)
    wins = Counter(r["better_for"].lower() for r in rows if r.get("better_for"))
    if wins:
        print("Attributes won: " + ", ".join(f"{k} {v}" for k, v in wins.most_common()))
        if wins[own] == sum(wins.values()) and sum(wins.values()) > 2:
            print("Our product wins every attribute. Readers will not believe it. Add the attributes where others are better.")
    else:
        print("No attribute has a winner marked in better_for.")
    if "--table" in argv:
        print("\n| | " + " | ".join(options) + " |\n|" + "---|" * (len(options) + 1))
        for a in attributes:
            line = []
            for o in options:
                r = cells.get((o, a), {})
                status = r.get("status", "").lower()
                sure = status in ("confirmed", "owner said") if o.lower() == own else status == "confirmed" and r.get("source_url")
                line.append((r.get("value") or "not confirmed") if sure else "not confirmed")
            print(f"| {a} | " + " | ".join(line) + " |")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
