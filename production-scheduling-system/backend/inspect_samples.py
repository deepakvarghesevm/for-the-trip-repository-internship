
import csv
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
raw_folder = project_folder / "data" / "raw"

for file_path in sorted(raw_folder.glob("*.csv")):
    print("\n" + "=" * 80)
    print("FILE:", file_path.name)
    print("=" * 80)

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for index, row in enumerate(reader):
            if index == 3:
                break

            print(f"\nROW {index + 1}")
            for column, value in row.items():
                print(f"  {column}: {value}")
