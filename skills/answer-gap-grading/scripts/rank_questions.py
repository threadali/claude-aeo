"""Sort graded questions into waves by their weakest score. Standard library only.

Usage
  python rank_questions.py --template > grades.csv
  python rank_questions.py grades.csv

First wave   gap 4 or 5, proof 4 or 5, fit 3 or more
Next         every score 3 or more, but not first wave
Waits        any score of 1 or 2
Not graded   a score or the grade is missing
The person's own question labels are kept. The total only orders questions inside a wave.
"""
import csv
import sys

COLUMNS = ["id", "question", "persona", "stage", "grade", "signs", "engines_run", "runs", "gap", "fit", "proof", "fact_we_add"]
WAVES = ["First wave", "Next", "Waits", "Not graded"]


def score(row, name):
    value = row.get(name, "")
    return int(value) if value.isdigit() and 1 <= int(value) <= 5 else None


def wave(gap, fit, proof, grade):
    if None in (gap, fit, proof) or not grade or grade.startswith("not"):
        return "Not graded"
    if min(gap, fit, proof) <= 2:
        return "Waits"
    return "First wave" if gap >= 4 and proof >= 4 else "Next"


def main(argv):
    if "--template" in argv:
        print(",".join(COLUMNS))
        return 0
    if not argv:
        print(__doc__)
        return 2
    with open(argv[0], encoding="utf-8-sig", newline="") as handle:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(handle)]
    notes = []
    for i, r in enumerate(rows, 1):
        r["id"] = r.get("id") or f"row {i}"
        g, f, p = (score(r, n) for n in ("gap", "fit", "proof"))
        grade = r.get("grade", "").lower()
        r["wave"], r["total"] = wave(g, f, p, grade), sum(x or 0 for x in (g, f, p))
        for name in ("gap", "fit", "proof"):
            if r.get(name) and score(r, name) is None:
                notes.append(f"{r['id']}: {name} is '{r[name]}', use a whole number from 1 to 5")
        if g and ((grade == "strong" and g >= 3) or (grade == "weak" and g <= 2)):
            notes.append(f"{r['id']}: grade {grade} does not fit a gap of {g}")
        if r["wave"] == "First wave" and not r.get("fact_we_add"):
            notes.append(f"{r['id']}: first wave, but no fact named. Proof of 4 or 5 needs one")
        if r.get("runs", "").isdigit() and int(r["runs"]) < 2 and r["wave"] != "Not graded":
            notes.append(f"{r['id']}: graded from one run")
    print("| Question | Grade | Gap | Fit | Proof | Total | Wave |\n|---|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda r: (WAVES.index(r["wave"]), -r["total"])):
        print(f"| {r['id']} {r.get('question', '')} | {r.get('grade') or 'not graded'} | {r.get('gap') or 'none'} | "
              f"{r.get('fit') or 'none'} | {r.get('proof') or 'none'} | {r['total'] if r['wave'] != 'Not graded' else 'none'} | {r['wave']} |")
    print("\n" + ", ".join(f"{w} {sum(r['wave'] == w for r in rows)}" for w in WAVES))
    for note in notes:
        print("Check", note)
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
