
import csv
from pathlib import Path

# Locate the project's data folder
project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data"

folders = ["raw", "processed"]

for folder in folders:
    folder_path = data_folder / folder

    print("\n" + "=" * 70)
    print(f"FOLDER: {folder.upper()}")
    print("=" * 70)

    for file_path in sorted(folder_path.glob("*.csv")):
        print(f"\nFILE: {file_path.name}")

        try:
            with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
                reader = csv.DictReader(file)

                print("COLUMNS:")
                print(reader.fieldnames)

                row_count = sum(1 for _ in reader)
                print(f"TOTAL ROWS: {row_count}")

        except Exception as error:
            print(f"Could not read file: {error}")
