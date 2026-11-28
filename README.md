# Sri Lanka Census 2024

[![Data Validation](https://github.com/d3e1c4/sri-lanka-census-2024/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/d3e1c4/sri-lanka-census-2024/actions/workflows/validate.yml)

Structured, analysis-ready datasets derived from Sri Lanka's **Census of Population and Housing 2024 (CPH 2024)**, published by the Department of Census and Statistics (DCS), Sri Lanka.

This independent project makes published aggregate census statistics easier to explore, analyze and visualize by providing consistent CSV and Excel files, machine-readable metadata, source references and automated data validation. It is intended for researchers, students, data analysts and developers.

## Overview

| Metric | Coverage |
| --- | ---: |
| Census year | 2024 |
| Datasets | 6 |
| Records across all datasets | 14,448 |
| Provinces represented | 9 |
| Districts represented | 25 |
| Divisional Secretariat (DS) divisions represented | 340 |
| Grama Niladhari (GN) records | 14,008 |
| National population in the supplied population tables | 21,781,800 |
| Available formats | CSV, XLSX |

All six datasets have passed automated internal validation. Known source limitations are documented and retained. The repository is under active development; coverage and figures reflect the source snapshot used by this project, not necessarily the latest DCS release or current administrative boundaries.

## Dataset catalog

| ID | Dataset | Records | Columns | Download |
| --- | --- | ---: | ---: | --- |
| A1 | District population by sex and age | 25 | 9 | [CSV](data/district/population_by_sex_and_age.csv) · [Excel](data/district/population_by_sex_and_age.xlsx) |
| A2 | District population by ethnic group | 25 | 13 | [CSV](data/district/population_by_ethnicity.csv) · [Excel](data/district/population_by_ethnicity.xlsx) |
| A3 | District population by religion | 25 | 9 | [CSV](data/district/population_by_religion.csv) · [Excel](data/district/population_by_religion.xlsx) |
| A4 | District migrant population by main reason for migration | 25 | 12 | [CSV](data/district/migrant_population_by_reason.csv) · [Excel](data/district/migrant_population_by_reason.xlsx) |
| A5 | DS division population by sex and age | 340 | 10 | [CSV](data/ds_division/population_by_sex_and_age.csv) · [Excel](data/ds_division/population_by_sex_and_age.xlsx) |
| GN1 | GN division population by sex and five-year age group | 14,008 | 39 | [CSV](data/gn_division/population_by_sex_and_age.csv) · [Excel](data/gn_division/population_by_sex_and_age.xlsx) |

To save an individual CSV or Excel file, open its link and select the download option on GitHub. To obtain the repository files together, use **Code → Download ZIP** on the repository page.

The 14,448 records are overlapping statistical observations across different tables and geographic levels, not distinct people. Dataset A4 covers **3,167,263 migrants**, not the entire population.

## Geographic coverage

```text
Sri Lanka
└── Province (9)
    └── District (25)
        └── Divisional Secretariat Division (340)
            └── Grama Niladhari Division (14,008 records)
```

- **District:** population by sex and broad age groups, ethnicity, religion and migration reasons.
- **DS division:** population by sex and broad age groups.
- **GN division:** population totals, male and female counts, and twenty age bands (0–4 through 95+), with administrative names and codes.

Province-level summaries can be derived from GN records. There are no individual-level census records, geographic boundary geometries or exact age-by-sex cross-tabulations in this repository. Not all CPH 2024 topics are covered.

## Quick start

Clone the repository and enter its root directory:

```bash
git clone https://github.com/d3e1c4/sri-lanka-census-2024.git
cd sri-lanka-census-2024
```

### Python (pandas)

Install pandas in a Python virtual environment (separate from the validator's dependencies):

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pandas
```

Read district population data and calculate the national population:

```python
import pandas as pd

population = pd.read_csv("data/district/population_by_sex_and_age.csv")

print(population[["district_name", "total_population"]].head())
print(population["total_population"].sum())  # 21781800
```

Join population and religion data at the district level:

```python
religion = pd.read_csv("data/district/population_by_religion.csv")

combined = population.merge(
    religion[["district_name", "census_year", "buddhist", "hindu"]],
    on=["district_name", "census_year"],
    validate="one_to_one",
)
```

Read GN data while preserving geographic identifiers and leading zeros:

```python
text_columns = [
    "gn_id", "country_code", "province_code", "district_code",
    "ds_code", "gn_code", "gn_number", "ds_id", "district_id", "province_id",
]

gn = pd.read_csv(
    "data/gn_division/population_by_sex_and_age.csv",
    dtype={column: "string" for column in text_columns},
    keep_default_na=False,
    na_values=[""],
)

# GN-derived provincial population totals
print(gn.groupby("province_name")["total_population"].sum())
```

### Excel and Power BI

- Open the XLSX files directly in Excel, using `cleaned_data` for A1–A5 and `GN_Data` for GN1.
- In Power BI, import the corresponding CSV or Excel worksheet.
- Set geographic codes, identifiers and GN numbers to **Text** before importing CSV data. Preserve leading zeros.
- Use whole-number types for census year and population counts.

## Data standards and analytical guidance

CSV files use UTF-8, a single header row, `snake_case` column names and plain integer population counts without thousands separators. Processed tables exclude national and geographic subtotal rows to avoid double counting. Percentages can be calculated from the corresponding counts and denominators.

| Dataset level | Record key |
| --- | --- |
| District | `district_name`, `census_year` |
| DS division | `district_name`, `ds_name`, `census_year` |
| GN division | `gn_id`, `census_year` |

- Use the matching geographic-level source table for analysis; label totals aggregated from GN data as GN-derived.
- Sex and age counts are separate distributions of the same population. Do not add them together or infer age-by-sex counts.
- Do not add `five_year_total`, `total_population` and age-band counts together, or add population totals across geographic levels or datasets.
- Use the migrant population denominator for migration-reason percentages. Return null or not applicable when a denominator is zero.
- DS names are not fully standardized across sources. Verify geographic mappings before joining across levels. GN IDs are project-generated from source codes; additional administrative IDs for A1–A5 remain deferred.

See the [data dictionary](metadata/data_dictionary.csv) and [naming conventions](docs/naming_conventions.md) for field-level definitions.

## Data quality and known limitations

| Known issue | Count |
| --- | ---: |
| Cross-level broad-age count discrepancies | 30 |
| Unverified DS name pairs | 18 |
| Missing GN numbers | 55 |
| GN age records zero-filled by the project | 5 |
| Documented GN name corrections | 4 |

The GN population input is marked **Provisional**. The inspected GN age and A1–A5 inputs do not establish their final or provisional status. National population totals agree across the supplied total-population tables, but some lower-level age counts differ. These discrepancies have not been silently corrected. Five GN records without matching age-source observations have zero population in the population source and were assigned zero age counts by the project; these are not independently reported age observations.

The [exception register](metadata/data_exceptions.csv) contains 113 entries, including a source-status limitation. These entries are documented fields, comparisons and limitations, not 113 unique erroneous people or places.

For details, see [data quality notes](docs/data_quality_notes.md) and the [GN dataset documentation](data/gn_division/README.md).

## Automated validation

The [GitHub Actions workflow](https://github.com/d3e1c4/sri-lanka-census-2024/actions/workflows/validate.yml) runs the Python validator on pushes, pull requests and manual dispatches. It checks CSV/XLSX consistency, schema, record counts, unique keys, data types, missing values, population totals, metadata consistency, available source-file checksums and documented cross-dataset exceptions.

Run the same read-only validator locally from the repository root:

```bash
python -m pip install -r requirements.txt
python scripts/validate_data.py
```

If original source workbooks are not available locally, use:

```bash
python scripts/validate_data.py --allow-missing-sources
```

The second command permits missing source workbooks but still checks the integrity of source files that are present. A successful run exits with status 0; a failed run exits with a nonzero status. Known registered exceptions do not cause a failure merely because they exist. Validation is an internal consistency check, not an independent DCS certification. The validator is tailored to the current dataset baseline and should be updated when datasets or documented exceptions change.

## Repository structure

```text
sri-lanka-census-2024/
├── .github/workflows/    # Automated data validation
├── data/
│   ├── district/        # District-level datasets
│   ├── ds_division/     # DS-level datasets
│   └── gn_division/     # GN-level dataset and documentation
├── docs/                # Methodology, quality notes and naming conventions
├── metadata/            # Dataset catalog, source inventory, dictionary and exceptions
├── scripts/             # Data preparation and validation utilities
├── sources/             # Original source workbooks, where available
├── CHANGELOG.md
├── README.md
└── requirements.txt
```

The existing preparation scripts support formatting, repository migration and schema standardization. They do not yet reproduce every cleaned dataset from the original workbooks; `reorganize_repository.py` is a one-time migration utility for the previous layout, not a routine maintenance command.

## Metadata and documentation

| Resource | Description |
| --- | --- |
| [Dataset catalog](metadata/datasets.csv) | Dataset coverage, dimensions, keys and file paths |
| [Source inventory](metadata/sources.csv) | Original source references, release status and SHA-256 checksums |
| [Data dictionary](metadata/data_dictionary.csv) | Column definitions, types, missingness and provenance |
| [Exception register](metadata/data_exceptions.csv) | Known discrepancies and source limitations |
| [Methodology](docs/methodology.md) | Data preparation and transformation procedures |
| [Naming conventions](docs/naming_conventions.md) | Repository and schema standards |
| [Data quality notes](docs/data_quality_notes.md) | Reconciliation results and known limitations |
| [GN documentation](data/gn_division/README.md) | Detailed GN-level data definitions and aggregation guidance |
| [Changelog](CHANGELOG.md) | Project changes and release history |

## Source and attribution

**Original data provider:** Department of Census and Statistics (DCS), Sri Lanka — Census of Population and Housing 2024.

- [Official Census 2024 data and publications](https://www.statistics.gov.lk/Population/StaticalInformation/CPH2024/)
- [Source inventory and provenance](metadata/sources.csv)

This is an independent data preparation project, not an official DCS publication and not affiliated with or endorsed by DCS. Credit DCS for the original statistics and this repository for data preparation, standardization and documentation. The applicable DCS reuse and redistribution terms have not been independently verified; no third-party data license is asserted by this project.

When referencing this project, include the repository URL, the release tag or commit used, and the relevant DCS source and release qualifications.

## Contributions

Corrections, suggestions and additional dataset contributions are welcome. Please use [GitHub Issues](https://github.com/d3e1c4/sri-lanka-census-2024/issues) to report problems and include the dataset ID, geographic key, column, observed value, expected value and supporting source evidence.

Preserve original source files unchanged, document corrections and discrepancies, update the metadata and changelog, and run validation before submitting changes or creating a release.