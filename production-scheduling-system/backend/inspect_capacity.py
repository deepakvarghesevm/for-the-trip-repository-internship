
import csv
from pathlib import Path
from collections import Counter

project = Path(__file__).resolve().parent.parent
file_path = project / "data" / "raw" / "capacity_calendar_demo.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file))

zero_rows = [
    row for row in rows
    if float(row["Capacity Qty"] or 0) == 0
]

print("Total records:", len(rows))
print("Zero-capacity records:", len(zero_rows))

print("\nZero-capacity records by shift:")
print(Counter(row["Shift"] for row in zero_rows))

print("\nZero-capacity records by date:")
print(Counter(row["Date"] for row in zero_rows).most_common(15))

print("\nSample zero-capacity records:")
for row in zero_rows[:10]:
    print(row)

print("\nNon-zero capacity sample:")
non_zero = [
    row for row in rows
    if float(row["Capacity Qty"] or 0) > 0
]

for row in non_zero[:5]:
    print(row)

