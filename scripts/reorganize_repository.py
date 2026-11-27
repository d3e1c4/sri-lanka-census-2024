
import sys
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT / "basic_population_tables"

APPLY = "--apply" in sys.argv

datasets = [
    (
        "district_level",
        "population_by_sex_and_age_according_to_districts_2024",
        "district",
        "population_by_sex_and_age",
    ),
    (
        "district_level",
        "population_by_ethnic_group_according_to_districts_2024",
        "district",
        "population_by_ethnicity",
    ),
    (
        "district_level",
        "population_by_religion_according_to_districts_2024",
        "district",
        "population_by_religion",
    ),
    (
        "district_level",
        "migrant_population_by_reason_for_migrating_according_to_districts_2024",
        "district",
        "migrant_population_by_reason",
    ),
    (
        "ds_level",
        "population_by_sex_age_according_to_ds_divisions_2024",
        "ds_division",
        "population_by_sex_and_age",
    ),
    (
        "gn_level",
        "population_by_sex_age_according_to_gn_divisions_2024",
        "gn_division",
        "population_by_sex_and_age",
    ),
]

moves = []

for old_level, old_name, new_level, new_name in datasets:

    old_folder = OLD / old_level / old_name

    # Processed CSV and Excel files
    for extension in (".csv", ".xlsx"):
        source = old_folder / f"{old_name}{extension}"

        destination = (
            ROOT / "data" / new_level
            / f"{new_name}{extension}"
        )

        moves.append((source, destination))

    # Preserve original source files
    source_folder = old_folder / "Sources"

    if not source_folder.is_dir():
        raise SystemExit(f"Missing source folder: {source_folder}")

    for file in sorted(source_folder.iterdir()):
        if file.is_file():
            destination = (
                ROOT / "sources" / new_level / file.name
            )
            moves.append((file, destination))

    # Preserve existing documentation
    readme = old_folder / "README.md"

    if readme.exists():
        destination = (
            ROOT / "data" / new_level / "README.md"
        )
        moves.append((readme, destination))

# Validate all paths before moving anything
destinations = set()

for source, destination in moves:

    if not source.is_file():
        raise SystemExit(f"Missing file: {source}")

    if destination.exists() or destination in destinations:
        raise SystemExit(f"Destination conflict: {destination}")

    destinations.add(destination)

# Move files or preview changes
for source, destination in moves:

    print(f"{source.relative_to(ROOT)}")
    print(f"  -> {destination.relative_to(ROOT)}")

    if APPLY:
        destination.parent.mkdir(
            parents=True, exist_ok=True
        )
        shutil.move(str(source), str(destination))

if APPLY:

    for folder in ("metadata", "docs", "scripts"):
        (ROOT / folder).mkdir(exist_ok=True)

    # Remove only empty old directories
    for folder in sorted(
        OLD.rglob("*"),
        key=lambda p: len(p.parts),
        reverse=True,
    ):
        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()

    if OLD.exists() and not any(OLD.iterdir()):
        OLD.rmdir()

print("-" * 60)
print(f"Files processed: {len(moves)}")
print(f"Mode: {'APPLY' if APPLY else 'DRY RUN'}")
