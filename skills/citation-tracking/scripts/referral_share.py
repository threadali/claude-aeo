"""Group an analytics export by AI assistant. Standard library only.

Usage
  python referral_share.py export.csv
  python referral_share.py this_month.csv --before last_month.csv

Reads a CSV with a source column (Session source, Session source / medium, Referrer or Source) and any of
Sessions, Engaged sessions, and Key events or Conversions. GA4 comment lines and total rows are skipped.
"""
import csv
import re
import sys
from collections import defaultdict

ASSISTANTS = [
    ("ChatGPT", r"(^|[./])chatgpt\.com|chat\.openai\.com|^chatgpt$"),
    ("Perplexity", r"perplexity(\.ai)?\b"),
    ("Claude", r"(^|[./])claude\.ai"),
    ("Gemini", r"gemini\.google\.com|^gemini$"),
    ("Copilot", r"copilot\.microsoft\.com|copilot\.com|^copilot$"),
    ("Other assistants", r"(^|\.)you\.com|phind\.com|kagi\.com|poe\.com|chat\.mistral\.ai|(^|\.)meta\.ai|grok\.com|chat\.deepseek\.com"),
]


def number(value):
    value = re.sub(r"[^\d.]", "", value or "")
    return float(value) if value else 0.0


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as handle:
        lines = [ln for ln in handle if ln.strip() and not ln.startswith("#")]
    reader = csv.DictReader(lines)
    names = reader.fieldnames or []

    def find(*wanted):
        return next((n for w in wanted for n in names if n and re.search(w, n, re.I)), None)

    source = find(r"session source", r"referrer", r"source")
    sessions = next((n for n in names if n and n.strip().lower() == "sessions"), None)
    engaged, events = find(r"^engaged sessions"), find(r"^key events", r"^conversions")
    if not source or not sessions:
        sys.exit(f"{path}: need a source column and a Sessions column. Found: {', '.join(n for n in names if n)}")
    totals, all_sessions, raw = defaultdict(lambda: [0.0, 0.0, 0.0]), 0.0, defaultdict(float)
    for row in reader:
        name = (row.get(source) or "").split(" / ")[0].strip().lower()
        if not name or name in ("total", "grand total", "totals"):
            continue
        amount = number(row.get(sessions))
        all_sessions += amount
        for label, pattern in ASSISTANTS:
            if re.search(pattern, name):
                bucket = totals[label]
                bucket[0] += amount
                bucket[1] += number(row.get(engaged)) if engaged else 0
                bucket[2] += number(row.get(events)) if events else 0
                raw[name] += amount
                break
    return totals, all_sessions, raw, bool(engaged), bool(events)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    now, total, raw, has_engaged, has_events = read(argv[0])
    old = read(argv[argv.index("--before") + 1])[0] if "--before" in argv else None
    print("| Assistant | Sessions | Engaged sessions | Key events | Sessions before |\n|---|---|---|---|---|")
    sums = [0.0, 0.0, 0.0, 0.0]
    for label, _ in ASSISTANTS:
        row = now.get(label, [0, 0, 0])
        before = old.get(label, [0])[0] if old is not None else None
        if not row[0] and not before:
            continue
        print(f"| {label} | {row[0]:g} | {f'{row[1]:g}' if has_engaged else 'not exported'} | "
              f"{f'{row[2]:g}' if has_events else 'not exported'} | {'no file' if before is None else f'{before:g}'} |")
        sums = [sums[0] + row[0], sums[1] + row[1], sums[2] + row[2], sums[3] + (before or 0)]
    print(f"| All assistants | {sums[0]:g} | {f'{sums[1]:g}' if has_engaged else 'not exported'} | "
          f"{f'{sums[2]:g}' if has_events else 'not exported'} | {'no file' if old is None else f'{sums[3]:g}'} |")
    print(f"\nShare of the {total:g} sessions in this file: {100 * sums[0] / total:.1f} percent" if total else "\nNo sessions in the file.")
    print("Sources matched: " + (", ".join(f"{k} {v:g}" for k, v in sorted(raw.items(), key=lambda x: -x[1])) or "none"))
    print("This is a floor. Visits with no referrer, app opens and Google AI feature clicks are not in it.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
