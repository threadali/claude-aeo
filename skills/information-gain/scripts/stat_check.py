"""Check a library of the business's own statistics before anyone quotes them. Standard library only.

Usage
  python stat_check.py --template > stats.csv
  python stat_check.py stats.csv
  python stat_check.py --share 127 310        one share with its likely range

For each row it recomputes the percentage from count and sample, gives the 95 percent range (Wilson method),
and flags small samples, missing dates or counting rules, and wording that does not match the numbers.
The range covers chance only. It cannot see a biased sample, so read how the records were chosen.
"""
import csv
import math
import re
import sys
from datetime import date

COLUMNS = ["id", "quote", "source_inside", "count", "sample", "date_from", "date_to", "how_counted", "attribution",
           "question_answered", "used_on", "status", "last_reviewed"]
MUST = ["quote", "source_inside", "sample", "date_from", "date_to", "how_counted", "attribution"]


def wilson(count, sample):
    z, p = 1.96, count / sample
    middle = (p + z * z / (2 * sample)) / (1 + z * z / sample)
    spread = z * math.sqrt(p * (1 - p) / sample + z * z / (4 * sample * sample)) / (1 + z * z / sample)
    return 100 * max(0, middle - spread), 100 * min(1, middle + spread)


def whole(value):
    value = (value or "").replace(",", "").strip()
    return int(value) if value.isdigit() else None


def advice(sample):
    if sample < 10:
        return "anecdote, tell it as a story with no percentage"
    if sample < 30:
        return "say it as a count, such as 7 of 22"
    if sample < 100:
        return "quote with the sample beside it, avoid splitting it further"
    return "fine to quote with sample and period"


def main(argv):
    if "--template" in argv:
        print(",".join(COLUMNS))
        return 0
    if len(argv) == 3 and argv[0] == "--share" and whole(argv[1]) is not None and whole(argv[2]):
        count, sample = whole(argv[1]), whole(argv[2])
        if count > sample:
            print("The count is larger than the sample.")
            return 1
        low, high = wilson(count, sample)
        print(f"{100 * count / sample:.1f} percent, likely range {low:.0f} to {high:.0f} percent. {advice(sample)}")
        return 0
    if len(argv) != 1:
        print(__doc__)
        return 2
    with open(argv[0], encoding="utf-8-sig", newline="") as handle:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(handle)]
    print("| Id | Share | Likely range | Sample | Use | Fix |\n|---|---|---|---|---|---|")
    for i, r in enumerate(rows, 1):
        count, sample = whole(r.get("count")), whole(r.get("sample"))
        fixes = [f"no {name.replace('_', ' ')}" for name in MUST if not r.get(name)]
        share = band = "none"
        if count is not None and sample:
            if count > sample:
                fixes.append("count is larger than sample")
            else:
                value = 100 * count / sample
                low, high = wilson(count, sample)
                share, band = f"{value:.1f}%", f"{low:.0f} to {high:.0f}%"
                said = re.search(r"(\d+(?:\.\d+)?)\s*(?:%|percent|per cent)", r.get("quote", ""))
                if said and abs(float(said.group(1)) - value) >= 1:
                    fixes.append(f"quote says {said.group(1)}, the numbers give {value:.1f}")
        if sample and str(sample) not in r.get("quote", "").replace(",", ""):
            fixes.append("sample is not in the quote")
        ends = re.search(r"20\d\d", r.get("date_to", ""))
        if ends and date.today().year - int(ends.group(0)) >= 3:
            fixes.append("data ended three or more years ago")
        print(f"| {r.get('id') or i} | {share} | {band} | {sample or 'none'} | {advice(sample) if sample else 'not quotable yet'} | {', '.join(fixes) or 'nothing'} |")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
