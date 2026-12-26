"""Check a question bank saved as CSV. Standard library only.

Usage
  python question_bank.py --template > questions.csv
  python question_bank.py questions.csv

Prints the persona by stage grid, the source mix, close wording to read, rows that may hold personal data,
and problem stage questions to check for product names (add --products "Name one;Name two").
"""
import csv
import re
import sys
from collections import Counter, defaultdict

COLUMNS = ["id", "question", "persona", "stage", "constraint", "source_tier", "source", "date_seen", "times_seen", "notes"]
STAGES = ["problem", "learning", "options", "comparison", "decision"]
TIERS = ["inside", "owned", "reviews", "communities", "search", "draft"]
STOP = set("a an the is are do does i my me we our you your of to in for and or it on with can how what why when which who will be should if".split())
PRIVATE = [("email address", r"[\w.+-]+@[\w-]+\.\w{2,}"), ("phone number", r"(?<!\d)(\+?\d[\d ()-]{8,}\d)(?!\d)"),
           ("order or ticket number", r"\b(order|ticket|invoice|account|policy)\s*(no\.?|number|#)?\s*[:#]?\s*\d{4,}\b"),
           ("street address", r"\b\d{1,5}\s+[A-Z][a-z]+\s+(Street|St|Road|Rd|Avenue|Ave|Lane|Drive|Close)\b")]


def terms(text):
    return {w.rstrip("s") for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP}


def main(argv):
    if "--template" in argv:
        print(",".join(COLUMNS))
        return 0
    if not argv:
        print(__doc__)
        return 2
    products = []
    if "--products" in argv:
        products = [p.strip().lower() for p in argv[argv.index("--products") + 1].split(";") if p.strip()]
    with open(argv[0], encoding="utf-8-sig", newline="") as handle:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(handle)]
    rows = [r for r in rows if r.get("question")]
    if not rows:
        print("No questions in the file.")
        return 1
    for i, r in enumerate(rows, 1):
        r["id"] = r.get("id") or str(i)
    grid = defaultdict(Counter)
    for r in rows:
        grid[r.get("persona") or "(none)"][r.get("stage", "").lower() or "(none)"] += 1
    print(f"Questions: {len(rows)}\n\n| Persona | " + " | ".join(STAGES) + " | other |\n|" + "---|" * (len(STAGES) + 2))
    for persona, counts in grid.items():
        other = sum(v for k, v in counts.items() if k not in STAGES)
        print(f"| {persona} | " + " | ".join(str(counts[s]) for s in STAGES) + f" | {other} |")
    for persona, counts in grid.items():
        thin = [s for s in STAGES if counts[s] < 8]
        if thin:
            print(f"Under 8 for {persona}: {', '.join(thin)}")
    for r in rows:
        r["tiers"] = [s.strip().lower() for s in re.split(r"[;,]", r.get("source_tier", "")) if s.strip()] or ["(none)"]
    tiers = Counter(t for r in rows for t in r["tiers"])
    print("\nSource tiers:", ", ".join(f"{t} {tiers[t]}" for t in TIERS + [t for t in tiers if t not in TIERS]))
    real = sum(any(t in TIERS[:-1] for t in r["tiers"]) for r in rows)
    print(f"From a real source: {round(100 * real / len(rows))} percent")
    print(f"With a constraint: {round(100 * sum(bool(r.get('constraint')) for r in rows) / len(rows))} percent")
    strong = [r for r in rows if len(set(r["tiers"]) - {"draft"}) > 1]
    print("In two or more tiers: " + (", ".join(r["id"] for r in strong) or "none"))
    for r in rows:
        text = " ".join((r["question"], r.get("notes", ""), r.get("source", "")))
        for label, pattern in PRIVATE:
            if re.search(pattern, text):
                print(f"May hold personal data ({label}): row {r['id']}")
        if r.get("stage", "").lower() == "problem" and any(p in r["question"].lower() for p in products):
            print(f"Product name in a problem question: row {r['id']}")
    for i, a in enumerate(rows):
        for b in rows[i + 1:]:
            x, y = terms(a["question"]), terms(b["question"])
            if x and y and len(x & y) / len(x | y) >= 0.65:
                print(f"Close wording, read both: rows {a['id']} and {b['id']}")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
