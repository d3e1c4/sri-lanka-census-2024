# Data preparation methodology

## Scope and provenance

The project prepares six tabular datasets from seven supplied DCS CPH 2024 workbooks. This document describes the preparation recorded in the earlier archive, GN README and metadata, and the subsequent repository standardization. It is not a fresh validation of the maintainer's local repository or an independent audit of DCS publications.

Source inventory: [sources.csv](../metadata/sources.csv). Dataset catalog: [datasets.csv](../metadata/datasets.csv). Preserve original source bytes and verify SHA-256 hashes against the inventory. Unknown release or download dates remain unspecified; archive timestamps are not official publication dates.

## A1–A5: district and DS tables

1. Extract the district or DS detail rows and retain the original population counts. Remove report titles, multi-row headings, blank layout cells and percentage rows from the analysis tables. Use the English geographic names and add census year 2024.
2. Exclude national totals and DS district subtotals from the detail table; retain them as reconciliation controls. Keep population counts as nonnegative integers. A4 uses the migrant population as its universe.
3. Retain the source categories. A5's actual last age-column heading is 65+, despite the English title inconsistency; use `age_65_plus`. The A4 heading “Returning for permanent” is clarified as `returning_for_permanent_residence` in the processed schema.
4. Export wide-format CSV and Excel tables. Percentages are derived from counts when required rather than duplicated as input rows.

## GN1: combining two inputs

The recorded GN preparation joins the population workbook and five-year age workbook on district, DS and GN code components (not names). Retain all 14,008 population-source keys, including five without age-source matches; 14,003 have matching age records. Remove source subtotal rows. The twenty age fields represent both sexes combined; the final band is 95+.

For the five unmatched GN keys, total, male and female population are zero in the population source. The processed age counts and `five_year_total` are zero-filled by the project, not reported age observations. Retain the exception lookup. Preserve 55 missing GN numbers as missing, not zero or GN codes. Four documented display-name corrections are retained. See the [GN README](../data/gn_division/README.md) and [exception register](../metadata/data_exceptions.csv) for exact records and rationale.

GN hierarchical IDs are constructed from source code components and are project-generated identifiers. New administrative identifiers for A1–A5 are deferred until verified geographic mappings are available.

## Repository standardization

- Numeric CSV formatting: remove thousands separators from integer count values without changing the underlying counts; preserve identifier strings.
- Restructure processed data and original inputs into separate geographic-level directories. Keep original filenames and contents.
- Rename headers consistently in CSV and XLSX, including relevant Excel table and dictionary labels. See [naming conventions](naming_conventions.md).
- Maintain machine-readable catalog, source inventory, dictionary and exception register in `metadata/`.

Existing utilities (`fix_csv_numeric_format.py`, `reorganize_repository.py`, `standardize_schema.py`) cover post-processing and repository migration, not a complete raw-to-clean rebuild. The reorganization utility is a one-time migration and expects the old layout. Do not rerun it on the standardized layout. Raw extraction and full reproducibility scripts are still future work. The current numeric-format utility should target `data/` after migration.

## Reconciliation and release checks

The supplied archive review compared CSV/XLSX pairs, count domains, keys, source counts and aggregation controls. See [data quality notes](data_quality_notes.md) for the historical comparison results. National totals agree across A1, A5 and GN, but lower-level age discrepancies remain unresolved. Do not force source-specific counts to match.

Before release, run automated checks on the current repository: file paths, CSV/XLSX parity, expected dimensions, header order versus dictionary, primary-key uniqueness, missingness, integer domains, sex/age/category sums, national totals, source hashes, and cross-level comparisons. Distinguish errors from known exceptions. Verify all DS mappings before asserting full cross-level coverage. Update metadata if changes are intentional.

## Limitations

There are no individual-level records, map geometries or exact age-by-sex cross-tabulations in these tables. Do not infer age ranges not aligned to the source bands, or assume GN source zeroes establish that an area is uninhabited. GN population source is provisional; other release statuses must not be inferred. Reuse permission and current local repository validation remain pending.
