import csv
from collections import defaultdict
from datetime import date
from pathlib import Path


CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "raw" / "capacity_calendar_demo.csv"
EXPECTED_RECORDS_PER_DATE = 50
ZERO_CHECK_FIELDS = ("Shift Minutes", "Break Minutes", "Net Capacity Minutes")
DETAIL_FIELDS = ("Shift Minutes", "Break Minutes", "Net Capacity Minutes", "Capacity Qty")
MAX_EXAMPLES = 10


def parse_integer(value):
    return int(value.strip())


def main():
    print("CAPACITY CALENDAR EXCEPTIONS")
    print(f"File: {CSV_PATH}")
    if not CSV_PATH.is_file():
        print("ERROR: CSV file was not found.")
        return

    required = {"Date", "Line Id", "Shift", *ZERO_CHECK_FIELDS, "Capacity Qty"}
    records_by_date = defaultdict(list)
    with CSV_PATH.open("r", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)
        missing = sorted(required - set(reader.fieldnames or []))
        if missing:
            print("ERROR: Required columns are missing: " + ", ".join(missing))
            return
        for row_number, row in enumerate(reader, start=2):
            try:
                for field in (*ZERO_CHECK_FIELDS, "Capacity Qty"):
                    row[field] = parse_integer(row[field])
                row["row_number"] = row_number
                records_by_date[row["Date"]].append(row)
            except (AttributeError, TypeError, ValueError):
                print(f"ERROR: Invalid numeric value on CSV row {row_number}; record skipped.")

    zero_field_dates = []
    fully_zero_dates = []
    partially_zero_dates = []
    fully_normal_dates = []

    for day in sorted(records_by_date):
        records = records_by_date[day]
        try:
            weekday = date.fromisoformat(day).strftime("%A")
        except ValueError:
            weekday = "Invalid date"

        affected = [
            row for row in records
            if any(row[field] == 0 for field in ZERO_CHECK_FIELDS)
        ]
        if affected:
            zero_field_dates.append((day, weekday, affected))

        # Net Capacity Minutes is the capacity measure used to classify dates.
        zero_capacity = [row for row in records if row["Net Capacity Minutes"] == 0]
        normal_capacity = [row for row in records if row["Net Capacity Minutes"] > 0]
        if len(records) == EXPECTED_RECORDS_PER_DATE and len(zero_capacity) == EXPECTED_RECORDS_PER_DATE:
            fully_zero_dates.append(day)
        elif zero_capacity and normal_capacity:
            partially_zero_dates.append((day, weekday, zero_capacity, records))
        elif len(records) == EXPECTED_RECORDS_PER_DATE and len(normal_capacity) == EXPECTED_RECORDS_PER_DATE:
            fully_normal_dates.append(day)

    print("\nDATES WITH ZERO SHIFT, BREAK, OR NET CAPACITY MINUTES")
    if not zero_field_dates:
        print("  None")
    for day, weekday, affected in zero_field_dates:
        lines = {row["Line Id"] for row in affected}
        shifts = sorted({row["Shift"] for row in affected})
        print(
            f"  {day} ({weekday}): {len(affected)} affected records, "
            f"{len(lines)} affected lines, shifts={', '.join(shifts)}"
        )

    print("\nPARTIAL ZERO-CAPACITY DATES (Net Capacity Minutes = 0 on some records)")
    if not partially_zero_dates:
        print("  None")
    for day, weekday, zero_records, records in partially_zero_dates:
        print(
            f"  {day} ({weekday}): {len(zero_records)} zero-capacity records, "
            f"{len(records) - len(zero_records)} normal-capacity records"
        )
        for row in zero_records[:MAX_EXAMPLES]:
            print(
                "    " + ", ".join(
                    f"{field}={row[field]}" for field in ("Date", "Line Id", "Shift", *DETAIL_FIELDS)
                )
            )
        if len(zero_records) > MAX_EXAMPLES:
            print(f"    ... {len(zero_records) - MAX_EXAMPLES} more zero-capacity records")

    print("\nDATE SUMMARY (full dates require exactly 50 records)")
    print(f"  Fully zero-capacity: {len(fully_zero_dates)}")
    print(f"  Partially zero-capacity: {len(partially_zero_dates)}")
    print(f"  Fully normal-capacity: {len(fully_normal_dates)}")


if __name__ == "__main__":
    main()
