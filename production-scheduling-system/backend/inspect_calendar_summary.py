
import csv
from pathlib import Path
from collections import defaultdict

project = Path(__file__).resolve().parent.parent
file_path = project / "data" / "raw" / "capacity_calendar_demo.csv"

calendar = defaultdict(list)

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    for row in csv.DictReader(file):
        calendar[row["Date"]].append(row)

print("TOTAL DATES:", len(calendar))

print("\nDATE-WISE SUMMARY")
print("-" * 75)

for date in sorted(calendar):
    records = calendar[date]
    zero = sum(float(r["Capacity Qty"] or 0) == 0 for r in records)
    shifts = sorted(set(r["Shift"] for r in records))
    lines = len(set(r["Line Id"] for r in records))

    print(
        f"{date} | Records: {len(records)} "
        f"| Lines: {lines} | Shifts: {shifts} "
        f"| Zero capacity: {zero}"
    )

