"""Summarise an AI answer log, or compare two of them. Standard library only, no network.

Usage
  python visibility_log.py --template > log.csv
  python visibility_log.py log.csv --domain example.com --brand "Example"
  python visibility_log.py compare last.csv this.csv --domain example.com --brand "Example"

One row per question, engine and run. Separate several domains or brands in a cell with a semicolon.
Leave a run out of the file when it was not done. Never fill it in from memory.
"""
import csv
import sys
from collections import Counter, defaultdict
from math import comb

COLUMNS = ["date", "question_id", "question", "stage", "engine", "run", "answer_strength", "cited_domains",
           "brands_mentioned", "us_cited", "us_mentioned", "us_primary", "described_as", "notes"]
YES = {"yes", "y", "true", "1"}


def option(argv, name):
    return argv[argv.index(name) + 1].strip() if name in argv and argv.index(name) + 1 < len(argv) else ""


def parts(cell):
    return [p.strip() for p in (cell or "").replace("|", ";").replace(",", ";").split(";") if p.strip()]


def host(value):
    value = value.lower().split("//")[-1].split("/")[0]
    return value[4:] if value.startswith("www.") else value


def load(path, domain, brand):
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as handle:
        for number, raw in enumerate(csv.DictReader(handle), 2):
            row = {(k or "").strip().lower().replace(" ", "_"): (v or "").strip() for k, v in raw.items() if k}
            if not row.get("question") or not row.get("engine"):
                print(f"Skipped line {number}: no question or engine")
                continue
            row["domains"] = [host(d) for d in parts(row.get("cited_domains"))]
            row["brands"] = parts(row.get("brands_mentioned"))
            own = any(d == domain or d.endswith("." + domain) for d in row["domains"]) if domain else False
            row["cited"] = row.get("us_cited", "").lower() in YES or own
            row["named"] = row.get("us_mentioned", "").lower() in YES or bool(brand) and brand.lower() in [b.lower() for b in row["brands"]]
            if own and row.get("us_cited", "").lower() == "no":
                print(f"Check line {number}: us_cited says no, but {domain} is in cited_domains")
            row["key"] = row.get("question_id") or row["question"].lower()
            rows.append(row)
    return rows


def settle(rows):
    """Per engine and question: cited or named in more than half the runs counts, anything less is unstable."""
    groups = defaultdict(list)
    for r in rows:
        groups[(r["engine"], r["key"])].append(r)
    out = {}
    for key, runs in groups.items():
        state = {"runs": len(runs), "question": runs[0]["question"], "stage": runs[0].get("stage", ""),
                 "primary": any(r.get("us_primary", "").lower() in YES for r in runs)}
        for field in ("cited", "named"):
            hits = sum(r[field] for r in runs)
            state[field] = hits * 2 > len(runs)
            state[field + "_unstable"] = 0 < hits < len(runs)
        strengths = Counter(r.get("answer_strength", "").lower() for r in runs if r.get("answer_strength"))
        state["strength"] = strengths.most_common(1)[0][0] if strengths else "not graded"
        out[key] = state
    return out


def percent(part, whole):
    return f"{round(100 * part / whole)}%" if whole else "none"


def summary(rows, domain, brand):
    states = settle(rows)
    print("| Engine | Questions | Runs | Cited in | Cited share | Named in | Named share | Primary | Unstable | Our share of all citations | Our share of all brand mentions |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for engine in sorted({e for e, _ in states}):
        mine = [s for (e, _), s in states.items() if e == engine]
        runs = [r for r in rows if r["engine"] == engine]
        domains = Counter(d for r in runs for d in set(r["domains"]))
        brands = Counter(b.lower() for r in runs for b in {x.lower() for x in r["brands"]})
        ours = sum(c for d, c in domains.items() if domain and (d == domain or d.endswith("." + domain)))
        cited, named = sum(s["cited"] for s in mine), sum(s["named"] for s in mine)
        print(f"| {engine} | {len(mine)} | {len(runs)} | {cited} | {percent(cited, len(mine))} | {named} | {percent(named, len(mine))} | "
              f"{sum(s['primary'] for s in mine)} | {sum(s['cited_unstable'] or s['named_unstable'] for s in mine)} | "
              f"{percent(ours, sum(domains.values()))} | {percent(brands[brand.lower()], sum(brands.values())) if brand else 'no brand given'} |")
    single = sum(s["runs"] < 2 for s in states.values())
    if single:
        print(f"\nWarning: {single} question and engine pairs have only one run. Treat them as unconfirmed.")
    for title, field in (("Most cited domains", "domains"), ("Most named brands", "brands")):
        counts = Counter(x for r in rows for x in set(r[field]))
        print(f"\n{title}: " + (", ".join(f"{k} {v}" for k, v in counts.most_common(12)) or "none logged"))
    print("\nWeak or mixed questions, by engine")
    for (engine, _), s in sorted(states.items()):
        if s["strength"] in ("weak", "mixed"):
            print(f"- {engine} | {s['strength']} | {s['stage']} | {s['question']}{'' if s['cited'] else ' | we are not cited'}")
    told = [(r["engine"], r["question"], r["described_as"]) for r in rows if r.get("described_as")]
    if told:
        print("\nHow the engines describe us, read each against the facts")
        for engine, question, text in dict.fromkeys(told):
            print(f"- {engine} | {text} | asked: {question}")


def compare(old, new):
    before, after = settle(old), settle(new)
    shared = sorted(set(before) & set(after))
    print("| Engine | Questions in both | Cited before | Cited now | Gained | Held | Lost | Reading |\n|---|---|---|---|---|---|---|---|")
    moved = []
    for engine in sorted({e for e, _ in shared}):
        keys = [k for k in shared if k[0] == engine]
        gained = [k for k in keys if after[k]["cited"] and not before[k]["cited"]]
        lost = [k for k in keys if before[k]["cited"] and not after[k]["cited"]]
        held = sum(before[k]["cited"] and after[k]["cited"] for k in keys)
        total = len(gained) + len(lost)
        if total:
            chance = min(1.0, 2 * sum(comb(total, i) for i in range(min(len(gained), len(lost)) + 1)) / 2 ** total)
            reading = f"a split this uneven happens by chance about {round(100 * chance)} times in 100"
        else:
            reading = "no change"
        print(f"| {engine} | {len(keys)} | {held + len(lost)} | {held + len(gained)} | {len(gained)} | {held} | {len(lost)} | {reading} |")
        moved += [("gained", engine, k) for k in gained] + [("lost", engine, k) for k in lost]
    for what, engine, k in moved:
        now = Counter(d for r in new if (r["engine"], r["key"]) == k for d in set(r["domains"]))
        was = {d for r in old if (r["engine"], r["key"]) == k for d in r["domains"]}
        fresh = [d for d, _ in now.most_common() if d not in was]
        shaky = " (unstable between runs)" if after[k]["cited_unstable"] or before[k]["cited_unstable"] else ""
        print(f"- {what} | {engine} | {after[k]['question']}{shaky} | new sources: {', '.join(fresh[:5]) or 'none'}")
    for label, a, b in (("Not rerun this time", before, after), ("New this time, no comparison", after, before)):
        only = sorted(set(a) - set(b))
        if only:
            print(f"\n{label}: {len(only)}")
            for k in only[:20]:
                print(f"- {k[0]} | {a[k]['question']}")


def main(argv):
    if "--template" in argv:
        print(",".join(COLUMNS))
        return 0
    domain, brand = host(option(argv, "--domain")), option(argv, "--brand")
    skip = {option(argv, "--domain"), option(argv, "--brand"), "--domain", "--brand"}
    files = [a for a in argv if a not in skip]
    if files and files[0] == "compare" and len(files) == 3:
        compare(load(files[1], domain, brand), load(files[2], domain, brand))
    elif len(files) == 1 and files[0] != "compare":
        rows = load(files[0], domain, brand)
        if not rows:
            print("No usable rows.")
            return 1
        summary(rows, domain, brand)
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
