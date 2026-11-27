
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"

APPLY = "--apply" in sys.argv

number_pattern = re.compile(
    r"[+-]?[0-9]{1,3}(?:,[0-9]{3})+"
)

csv_files = sorted(DATA_DIR.rglob("*.csv"))

total_changes = 0

for file in csv_files:

    with file.open(
        "r", encoding="utf-8-sig", newline=""
    ) as f:
        rows = list(csv.reader(f))

    if not rows:
        continue

    headers = rows[0]
    changes = 0

    for row in rows[1:]:
        for i, value in enumerate(row):

            header = headers[i].lower()

            # Preserve geographic identifiers and names
            if any(
                part in header.split("_")
                for part in ("id", "code", "name", "number")
            ):
                continue

            value = value.strip()

            if number_pattern.fullmatch(value):
                row[i] = value.replace(",", "")
                changes += 1

    if changes and APPLY:
        temporary = file.with_suffix(".csv.tmp")

        with temporary.open(
            "w", encoding="utf-8", newline=""
        ) as f:
            csv.writer(f).writerows(rows)

        temporary.replace(file)

    status = "FIXED" if APPLY else "PREVIEW"

    print(f"[{status}] {file.name}")
    print(f"  Numeric cells: {changes:,}")

    total_changes += changes

print("-" * 50)
print(f"CSV files scanned: {len(csv_files)}")
print(f"Total numeric cells: {total_changes:,}")
print(f"Mode: {'APPLY' if APPLY else 'DRY RUN'}")
