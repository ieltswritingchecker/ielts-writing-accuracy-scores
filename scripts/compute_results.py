"""Recompute the published accuracy figures from the score file.

Usage: python3 scripts/compute_results.py
Needs Python 3 only. Prints the results and writes them to results/results.md.

Gap = tool score minus official score. IELTS Writing Checker scored every response three times,
so its figures use all three scores of each response.
"""
import csv
import pathlib
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCORES = ROOT / "data" / "ielts-writing-checker-accuracy-scores-2026-12-16.csv"
RESULTS = ROOT / "results" / "results.md"

TOOLS = {
    "IELTS Writing Checker": ["ielts_writing_checker_1", "ielts_writing_checker_2", "ielts_writing_checker_3"],
    "ChatGPT": ["chatgpt"],
    "Engnovate": ["engnovate"],
    "Writing9": ["writing9"],
}
TASKS = {
    "Academic Task 1": lambda row: row["module"] == "Academic" and row["task"] == "Task 1",
    "General Training Task 1": lambda row: row["module"] == "General Training" and row["task"] == "Task 1",
    "Task 2": lambda row: row["task"] == "Task 2",
}
SOURCES = {
    "IELTS website samples": lambda row: row["source"].startswith("IELTS.org"),
    "Official IELTS Practice Materials": lambda row: row["source"].startswith("Official IELTS Practice Materials"),
    "Cambridge IELTS 18–20": lambda row: row["source"].startswith("Cambridge IELTS"),
}


def gaps(rows, columns):
    return [Fraction(row[column]) - Fraction(row["official_score"]) for row in rows for column in columns]


def mean(values):
    return sum(values, Fraction(0)) / len(values)


def average_error(rows, columns):
    return mean([abs(gap) for gap in gaps(rows, columns)])


def share_within(rows, columns, limit):
    hits = [abs(gap) <= limit for gap in gaps(rows, columns)]
    return f"{rounded(Fraction(100 * sum(hits), len(hits)), 1)}% ({sum(hits)} of {len(hits)})"


def rounded(value, places):
    exact = Decimal(value.numerator) / Decimal(value.denominator)
    return str(exact.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP))


def table(header, lines):
    rows = [header, ["---"] * len(header), *lines]
    return "\n".join("| " + " | ".join(row) + " |" for row in rows)


def overall_line(name, rows, columns):
    return [
        name,
        rounded(average_error(rows, columns), 2),
        share_within(rows, columns, Fraction(1, 2)),
        share_within(rows, columns, 1),
        rounded(mean(gaps(rows, columns)), 2),
    ]


def group_table(label, groups, rows):
    lines = []
    for name, belongs in groups.items():
        subset = [row for row in rows if belongs(row)]
        lines.append([name, str(len(subset)), *(rounded(average_error(subset, columns), 2) for columns in TOOLS.values())])
    return table([label, "Responses", *TOOLS], lines)


def main():
    with open(SCORES, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    header = ["Tool", "Average error", "Within 0.5", "Within 1", "Average gap"]
    runs = TOOLS["IELTS Writing Checker"]
    text = "\n\n".join([
        "# Results",
        f"Written by `scripts/compute_results.py` from {len(rows)} responses. All errors and gaps are in bands.",
        "## All responses",
        table(header, [overall_line(name, rows, columns) for name, columns in TOOLS.items()]),
        "IELTS Writing Checker has three scores for each response, so its counts are out of 219. "
        "A negative average gap means the tool scored lower than the official score on average.",
        "## Average error by task",
        group_table("Task", TASKS, rows),
        "## Average error by source",
        group_table("Source", SOURCES, rows),
        "## The three IELTS Writing Checker runs",
        table(["Run", *header[1:]], [overall_line(str(i), rows, [column]) for i, column in enumerate(runs, 1)]),
    ]) + "\n"
    RESULTS.parent.mkdir(exist_ok=True)
    RESULTS.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
