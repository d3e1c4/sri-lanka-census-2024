# Naming and schema conventions

## Repository and paths

| Component | Convention | Example |
| --- | --- | --- |
| GitHub repository | lower-case kebab-case | `sri-lanka-census-2024` |
| Data directories | lower-case snake_case | `ds_division` |
| Processed filenames | lower-case snake_case | `population_by_sex_and_age.csv` |
| Column names | lower-case snake_case | `district_name` |
| Root documentation | conventional names | `README.md`, `CHANGELOG.md`, `CITATION.cff` |
| Source filenames | preserve stored original names | `a1_population_by_sex_and_age_according_to_districts_2024.xlsx` |

Use `data/district/`, `data/ds_division/` and `data/gn_division/` for processed data. CSV and XLSX pairs share a filename stem. The geographic directory disambiguates identical stems. The repository and `census_year` identify the census year; no year suffix is needed on current processed files. Use repository-relative paths in metadata.

## Standardized fields

| Previous field | Current field |
| --- | --- |
| `district` | `district_name` |
| `ds_division` | `ds_name` |
| `year` | `census_year` |
| `population_total` | `total_population` |
| `age_0_14` | `age_00_14` |
| `indian_tamil` | `indian_tamil_malaiyaga_thamilar` |
| `sri_lanka_muslim` | `sri_lanka_moor_muslim` |

Use `total_migrant_population` for the migrant population universe, `male` and `female` for sex totals, and the source-specific category names for ethnicity, religion and migration. Use two digits for age endpoints below 10, e.g. `age_00_04`, `age_05_09`; use `age_65_plus` or `age_95_plus` for open-ended groups where applicable. Do not change age boundaries or category meanings just to match names.

## Types, nulls and keys

- Counts: nonnegative integers, exported without thousands separators. Year: integer 2024. Excel may display thousands separators while keeping numeric cells.
- Names, codes and IDs: text; preserve leading zeros. Missing `gn_number` values remain blank in CSV. Zero is a numeric value, not a generic missing-value marker.
- District tables: (`district_name`, `census_year`). DS table: (`district_name`, `ds_name`, `census_year`). GN table: (`gn_id`, `census_year`). Existing GN IDs use slash-separated code components, e.g. `LK/11/03/005`; these are project-generated keys, not official IDs themselves.
- One header row; no blank layout rows, merged headers or subtotal rows in processed analysis tables. Keep column order consistent across CSV/XLSX pairs and the metadata dictionary.
- UTF-8 CSV, standard comma delimiter and CSV quoting. Do not replace delimiter commas or commas inside legitimate text. Keep one dataset per CSV file.

The [data dictionary](../metadata/data_dictionary.csv) defines the current dataset-specific schema. For future additions, verify source definitions, update dictionary and catalog together, and document schema changes in the changelog. Cross-level name differences remain in the exception register until verified; do not silently normalize geographic names or invent codes.
