import csv
from collections import Counter, defaultdict
from pathlib import Path


CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "raw" / "capacity_calendar_demo.csv"
EXPECTED_LINES_PER_DATE = 25
EXPECTED_SHIFTS_PER_DATE = 2
NUMERIC_FIELDS = (
    "Shift Minutes",
    "Break Minutes",
    "Net Capacity Minutes",
    "Capacity Qty",
)
CONSISTENCY_FIELDS = (
    "Shift Minutes",
    "Break Minutes",
    "Net Capacity Minutes",
)
MAX_EXAMPLES = 10


def show_issue(title, records):
    """Print a count and at most MAX_EXAMPLES record descriptions."""
    print(f"\n{title}: {len(records)}")
    for record in records[:MAX_EXAMPLES]:
        print(f"  CSV row {record['row_number']}: {record['details']}")
    if len(records) > MAX_EXAMPLES:
        print(f"  ... {len(records) - MAX_EXAMPLES} more")


def main():
    print("CAPACITY CALENDAR CONSISTENCY INSPECTION")
    print(f"File: {CSV_PATH}")

    if not CSV_PATH.is_file():
        print("ERROR: CSV file was not found.")
        return

    with CSV_PATH.open("r", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)
        required = {"Date", "Line Id", "Shift", *NUMERIC_FIELDS}
        headers = set(reader.fieldnames or [])
        missing = sorted(required - headers)
        if missing:
            print("ERROR: Required columns are missing: " + ", ".join(missing))
            return

        rows = []
        for row_number, row in enumerate(reader, start=2):
            row["row_number"] = row_number
            rows.append(row)

    dates = sorted({row["Date"] for row in rows})
    lines = sorted({row["Line Id"] for row in rows})
    shifts = sorted({row["Shift"] for row in rows})
    print("\nOVERALL COUNTS")
    print(f"  Records: {len(rows)}")
    print(f"  Unique dates: {len(dates)}")
    print(f"  Unique production lines: {len(lines)}")
    print(f"  Unique shifts: {len(shifts)}")
    print(f"  Dates: {', '.join(dates) if dates else '(none)'}")
    print(f"  Shifts: {', '.join(shifts) if shifts else '(none)'}")

    by_date = defaultdict(list)
    by_key = defaultdict(list)
    for row in rows:
        by_date[row["Date"]].append(row)
        by_key[(row["Date"], row["Line Id"], row["Shift"])].append(row)

    date_issues = []
    for date in dates:
        date_rows = by_date[date]
        date_lines = {row["Line Id"] for row in date_rows}
        date_shifts = {row["Shift"] for row in date_rows}
        if len(date_lines) != EXPECTED_LINES_PER_DATE or len(date_shifts) != EXPECTED_SHIFTS_PER_DATE:
            date_issues.append({
                "row_number": min(row["row_number"] for row in date_rows),
                "details": (
                    f"Date={date}; lines={len(date_lines)} (expected {EXPECTED_LINES_PER_DATE}); "
                    f"shifts={len(date_shifts)} (expected {EXPECTED_SHIFTS_PER_DATE})"
                ),
            })
    show_issue("DATES WITH UNEXPECTED LINE OR SHIFT COUNTS", date_issues)

    duplicates = []
    for (date, line, shift), matching_rows in by_key.items():
        if len(matching_rows) > 1:
            duplicates.append({
                "row_number": matching_rows[0]["row_number"],
                "details": f"Date={date}, Line Id={line}, Shift={shift}; occurrences={len(matching_rows)}",
            })
    show_issue("DUPLICATE DATE + LINE ID + SHIFT COMBINATIONS", duplicates)

    parsed = defaultdict(list)
    invalid_numeric = []
    for row in rows:
        row_values = {}
        for field in NUMERIC_FIELDS:
            try:
                row_values[field] = int(row[field].strip())
            except (AttributeError, TypeError, ValueError):
                invalid_numeric.append({
                    "row_number": row["row_number"],
                    "details": f"Date={row['Date']}, Line Id={row['Line Id']}, Shift={row['Shift']}; {field}={row.get(field)!r}",
                })
        if len(row_values) == len(NUMERIC_FIELDS):
            parsed[row["row_number"]] = row_values

    print("\nVALUE RANGES")
    for field in NUMERIC_FIELDS:
        values = [value[field] for value in parsed.values()]
        if values:
            distinct = sorted(set(values))
            print(f"  {field}: min={min(values)}, max={max(values)}, distinct={distinct}")
        else:
            print(f"  {field}: no valid numeric values")

    consistency_issues = []
    for field in CONSISTENCY_FIELDS:
        counts = Counter(value[field] for value in parsed.values())
        if len(counts) > 1:
            expected_value = counts.most_common(1)[0][0]
            for row in rows:
                values = parsed.get(row["row_number"])
                if values is not None and values[field] != expected_value:
                    consistency_issues.append({
                        "row_number": row["row_number"],
                        "details": (
                            f"Date={row['Date']}, Line Id={row['Line Id']}, Shift={row['Shift']}; "
                            f"{field}={values[field]} (most common value={expected_value})"
                        ),
                    })
    show_issue("RECORDS THAT DIFFER FROM THE MOST COMMON SHIFT/BREAK/NET VALUE", consistency_issues)
    show_issue("INVALID OR EMPTY NUMERIC VALUES", invalid_numeric)

    formula_issues = []
    for row in rows:
        values = parsed.get(row["row_number"])
        if values is None:
            continue
        expected_net = values["Shift Minutes"] - values["Break Minutes"]
        if values["Net Capacity Minutes"] != expected_net:
            formula_issues.append({
                "row_number": row["row_number"],
                "details": (
                    f"Date={row['Date']}, Line Id={row['Line Id']}, Shift={row['Shift']}; "
                    f"Net Capacity Minutes={values['Net Capacity Minutes']}, "
                    f"expected={expected_net} ({values['Shift Minutes']} - {values['Break Minutes']})"
                ),
            })
    show_issue("RECORDS FAILING NET CAPACITY FORMULA", formula_issues)

    total_issues = len(date_issues) + len(duplicates) + len(consistency_issues) + len(invalid_numeric) + len(formula_issues)
    print("\nSUMMARY")
    print(f"  Issue groups with failing records: {sum(bool(items) for items in (date_issues, duplicates, consistency_issues, invalid_numeric, formula_issues))}")
    print(f"  Total reported issue instances: {total_issues}")


if __name__ == "__main__":
    main()
