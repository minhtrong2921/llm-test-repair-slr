"""Recompute the numbers reported in the paper from the CSV files in data/.

Usage: python verify_counts.py
Needs Python 3.8 or later, no extra packages. Exits with code 1 if any number differs.
"""
import csv
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def read(name):
    with open(DATA / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def labels(row, axis):
    return {x.strip() for x in row[axis].split(",")}


def ref(text):
    """Reference number in the paper, e.g. 'TaRGET [1]' -> 1. The number links the four files."""
    return int(re.search(r"\[(\d+)\]", text).group(1))


studies = read("included_studies.csv")
extraction = read("extraction_table.csv")
taxonomy = read("taxonomy_labels.csv")
quality = [r for r in read("quality_assessment.csv") if r["Study"] != "Mean"]

checks = []


def check(name, actual, expected):
    checks.append(actual == expected)
    print(f"{'OK  ' if actual == expected else 'DIFF'} {name}: {actual}" + ("" if actual == expected else f" (paper: {expected})"))


print("PRISMA flow (counts from search_log.md)")
databases = {"arXiv": 277, "IEEE Xplore": 123, "ACM DL": 75, "ScienceDirect": 149}
check("Records from databases", sum(databases.values()), 624)
check("ScienceDirect sub-queries q1-q4", 4 + 3 + 141 + 1, databases["ScienceDirect"])
check("Records identified, with 4 from snowballing", 624 + 4, 628)
check("After removing 35 duplicates", 628 - 35, 593)
check("After excluding 562 at title and abstract", 593 - 562, 31)
check("After excluding 10 at full text", 31 - 10, len(studies))

print("\nThe four files cover the same studies")
ids = {ref(r["reference_in_paper"]) for r in studies}
check("Included studies", len(ids), 21)
check("Extraction table", {ref(r["Study (year)"]) for r in extraction} == ids, True)
check("Taxonomy labels", {ref(r["Study"]) for r in taxonomy} == ids, True)
check("Quality scores", {ref(r["Study"]) for r in quality} == ids, True)

print("\nTaxonomy (Fig. 2, Section IV)")
expected = {
    "T": {"T1": 13, "T2": 5, "T3": 4, "T4": 4},
    "K": {"K1": 2, "K2": 19, "K3": 10, "K4": 15},
}
for axis, want in expected.items():
    count = Counter(x for r in taxonomy for x in labels(r, axis))
    for label, n in want.items():
        check(f"{label} of 21", count[label], n)
k4 = [r for r in taxonomy if "K4" in labels(r, "K")]
check("K4 studies that also use C4", sum("C4" in labels(r, "C") for r in k4), 14)
check("C5 appears only in T4", all("T4" in labels(r, "T") for r in taxonomy if "C5" in labels(r, "C")), True)
context = Counter(x for r in taxonomy for x in labels(r, "C"))
print("     Input context: " + ", ".join(f"{k} {context[k]}" for k in sorted(context)))

print("\nLanguages and platforms (Section VI-A)")
for language, n in {"Java": 16, "Android": 3, "Python": 2, "Go": 2}.items():
    check(language, sum(bool(re.search(rf"\b{language}\b", r["Test type"])) for r in extraction), n)

print("\nQuality assessment (Table III)")
items = ["QA1", "QA2", "QA3", "QA4", "QA5", "QA6"]
totals = [sum(float(r[q]) for q in items) for r in quality]
check("Totals match the item scores", totals == [float(r["Total"]) for r in quality], True)
check("Lowest and highest total", (min(totals), max(totals)), (2, 6))
check("Mean", round(statistics.mean(totals), 2), 5.17)
check("Median", statistics.median(totals), 5.5)
check("Studies that report cost fully (QA5 = 1)", sum(float(r["QA5"]) == 1 for r in quality), 11)
for q, mean in zip(items, [0.95, 0.93, 0.98, 0.86, 0.57, 0.88]):
    check(f"Mean {q}", round(statistics.mean(float(r[q]) for r in quality), 2), mean)

print(f"\n{sum(checks)}/{len(checks)} checks match the paper")
sys.exit(not all(checks))
