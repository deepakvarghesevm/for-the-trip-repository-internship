import csv
from pathlib import Path
from collections import defaultdict
from datetime import datetime

project = Path(__file__).resolve().parent.parent
file_path = project / "data" / "raw" / "capacity_calendar_demo.csv"

date_summary = defaultdict(lambda: {
    "records": 0,
    "zero_capacity": 0
})

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        date = row["Date"]
        capacity = float(row["Capacity Qty"] or 0)

        date_summary[date]["records"] += 1

        if capacity == 0:
            date_summary[date]["zero_capacity"] += 1

print("DATE RANGE")
print("First date:", min(date_summary))
print("Last date:", max(date_summary))
print("Total dates:", len(date_summary))

print("\nDATES WITH ZERO CAPACITY")
print("-" * 60)

for date in sorted(date_summary):
    if date_summary[date]["zero_capacity"] > 0:
        weekday = datetime.strptime(date, "%Y-%m-%d").strftime("%A")

        print(
            f"{date} | {weekday} | "
            f"Zero capacity: {date_summary[date]['zero_capacity']} "
            f"| Total records: {date_summary[date]['records']}"
        )