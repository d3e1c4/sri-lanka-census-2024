# Sri Lanka Census 2024

Structured, analysis-ready datasets derived from Sri Lanka's Census of Population and Housing 2024 (CPH 2024), prepared for data analysis, research, education and visualization.

**Status:** pre-release. This is an independent data preparation project, not an official Department of Census and Statistics (DCS) publication. Redistribution terms and final repository-wide automated validation remain pending.

## Dataset catalog

| ID | Dataset | Records | Columns | Files |
| --- | --- | ---: | ---: | --- |
| A1 | District population by sex and age | 25 | 9 | [CSV](data/district/population_by_sex_and_age.csv) · [Excel](data/district/population_by_sex_and_age.xlsx) |
| A2 | District population by ethnic group | 25 | 13 | [CSV](data/district/population_by_ethnicity.csv) · [Excel](data/district/population_by_ethnicity.xlsx) |
| A3 | District population by religion | 25 | 9 | [CSV](data/district/population_by_religion.csv) · [Excel](data/district/population_by_religion.xlsx) |
| A4 | District migrant population by main reason for migration | 25 | 12 | [CSV](data/district/migrant_population_by_reason.csv) · [Excel](data/district/migrant_population_by_reason.xlsx) |
| A5 | DS division population by sex and age | 340 | 10 | [CSV](data/ds_division/population_by_sex_and_age.csv) · [Excel](data/ds_division/population_by_sex_and_age.xlsx) |
| GN1 | GN division population by sex and five-year age group | 14,008 | 39 | [CSV](data/gn_division/population_by_sex_and_age.csv) · [Excel](data/gn_division/population_by_sex_and_age.xlsx) |

There are 14,448 records across six tables. These are overlapping statistical observations, not distinct people. Do not add record counts or population totals across datasets to estimate national population. The supplied total-population tables report 21,781,800 persons; A4 covers 3,167,263 migrants only. These figures refer to the inspected source snapshot, not necessarily the latest DCS release.

## Geographic coverage and scope

- District: 25 districts; sex and broad age groups, ethnicity, religion and migration reasons.
- Divisional Secretariat (DS) division: 340 records; sex and broad age groups.
- Grama Niladhari (GN) division: 14,008 records representing 9 provinces, 25 districts and 340 DS divisions; sex totals and twenty age bands.

Coverage refers to the supplied census tables, not current administrative boundaries. This repository does not contain individual-level records, map geometries, or exact age-by-sex cross-tabulations. It does not yet cover every Census 2024 subject.

## Quick start

### Python

From the repository root, install pandas in a Python virtual environment and run:

```python
import pandas as pd

population = pd.read_csv("data/district/population_by_sex_and_age.csv")
print(population[["district_name", "total_population"]].head())
print(population["total_population"].sum())

# Preserve leading zeros and identifiers in GN data.
text_columns = ["gn_id", "country_code", "province_code", "district_code",
                "ds_code", "gn_code", "gn_number", "ds_id", "district_id", "province_id"]
gn = pd.read_csv("data/gn_division/population_by_sex_and_age.csv",
                 dtype={column: "string" for column in text_columns},
                 keep_default_na=False, na_values=[""])
print(gn.groupby("district_name")["total_population"].sum())
```

For Excel, open the XLSX file directly; use `cleaned_data` for A1–A5 and `GN_Data` for GN1. If importing a CSV in Excel or Power BI, assign geographic code/ID columns the Text type before loading. Population counts and census year are integers. CSV files use UTF-8 and plain integer counts without thousands separators.

## Using the data correctly

- Use the matching geographic level's source table for analysis. Label rollups from GN data as GN-derived.
- Join district datasets on `district_name` and `census_year`; check uniqueness before joining. DS-level keys also require `ds_name`. GN records use `gn_id` and `census_year`.
- Do not assume DS spellings match across levels. Verified geographic crosswalks and additional administrative IDs for A1–A5 are deferred.
- Sex totals and age groups are separate classifications of the same people. Calculate percentages from the appropriate count and denominator; return null/not applicable for a zero denominator.
- Do not sum `five_year_total`, `total_population` and age-band counts together. Do not add district, DS and GN totals together.

## Data quality and limitations

The GN population input is labelled **Provisional**. The GN five-year age input and the inspected A1–A5 headings do not establish their final/provisional status. National counts agree across the supplied population tables, but some broad-age counts differ at district and DS levels. Five GN age records were filled with zero by the project; 55 GN numbers are missing; four GN names were corrected. Eighteen DS name differences require verification. The 113-entry exception register describes fields, comparisons and limitations, not 113 unique erroneous people or places.

See [data quality notes](docs/data_quality_notes.md), [exception register](metadata/data_exceptions.csv) and the [GN-specific README](data/gn_division/README.md). Earlier checks refer to the supplied archive; rerun validation against the current files before release.

## Repository layout

```text
data/          # Processed CSV and Excel tables by geographic level
sources/       # Local original source workbooks, subject to redistribution terms
metadata/      # Dataset catalog, source inventory, dictionary and exceptions
scripts/       # Preparation and maintenance utilities
docs/         # Methodology, naming conventions and quality notes
```

## Metadata and documentation

- [Dataset catalog](metadata/datasets.csv): coverage, paths, keys and source references.
- [Source inventory](metadata/sources.csv): source titles, release qualifications, checksums and reuse status.
- [Data dictionary](metadata/data_dictionary.csv): field definitions, data types, missingness and provenance.
- [Methodology](docs/methodology.md) and [naming conventions](docs/naming_conventions.md).
- [Changelog](CHANGELOG.md) and [citation metadata](CITATION.cff).

## Source, attribution and reuse

Original provider: **Department of Census and Statistics (DCS), Sri Lanka — Census of Population and Housing 2024**. See the [official source collection](https://www.statistics.gov.lk/Population/StaticalInformation/CPH2024/).

Credit DCS for the original statistics and the repository maintainer(s) for cleaning, restructuring and documentation. When citing a released version, include its version/tag and repository URL; retain the original source qualifications. The citation metadata is a template until the maintainer's name and release details are supplied.

No open-data or redistribution license is asserted for DCS data or workbooks. Public access to a government source does not itself establish permission to redistribute. Verify the applicable terms before publishing original or processed data. Keep restricted source files local and retain provenance and checksums in metadata. A separate licensing decision is required before public release.

## Contributions and maintenance

Report issues with dataset ID, geographic key, column, observed value, expected value and source evidence. Preserve source files unchanged; do not silently overwrite conflicting observations. Update metadata, quality notes and changelog when data changes. Run validation before making a versioned release.
