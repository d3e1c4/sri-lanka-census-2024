# GN division population by sex and age — 2024

> Documentation update: file and column names aligned with the standardized repository layout. Validation figures below are historical results from the earlier workbook, not a new validation of the current local files. See the [source inventory](../../metadata/sources.csv) for original input paths under `sources/gn_division/`, the [data dictionary](../../metadata/data_dictionary.csv), and the [data quality notes](../../docs/data_quality_notes.md).

This README accompanies the cleaned GN-level CSV and workbook in the Sri Lanka Census 2024 repository. The original preparation was documented for Sri Lanka Population Explorer — Census 2024.

The dataset provides Census 2024 population totals, male and female counts, and twenty five-year age groups for 14,008 GN records. It supports aggregation through **Country → Province → District → DS Division → GN Division**.

**Dataset status:** a project-prepared derivative of DCS tables. The population source is marked **Provisional**; the five-year age source does not explicitly identify its final/provisional status. Cleaning, reconciliation, and agreement of national totals do not certify the entire workbook as a final DCS release.

**Documentation and validation date:** 26 November 2026.

# Workbook and coverage

| Item | Value |
| - | - |
| Documented workbook | `population_by_sex_and_age.xlsx` |
| Worksheet | `GN_Data` |
| Records | 14,008, excluding the header |
| Columns | 39 |
| Row meaning | One GN record for Census 2024 |
| Primary key | `gn_id` |
| Country | Sri Lanka |
| Census year | 2024 |
| Provinces | 9 |
| Districts | 25 |
| DS divisions | 340 |
| GN records | 14,008 |
| Population units | Persons |

Coverage refers to the administrative records represented in the supplied Census tables, not a certification of the current legal number or boundaries of GN divisions. The workbook contains no country, province, district, or DS subtotal rows; derive those totals by grouping GN records.

Keep this documentation with the workbook. If the workbook is renamed, update the filename above. If its contents change, rerun validation and update this README.

# Source data and release status

The original statistical provider is the **Department of Census and Statistics (DCS), Sri Lanka**. The combined workbook is a project output, not an original DCS publication.

| Source | Local input used | Role | Release status in the inspected input |
| - | - | - | - |
| GN-level Population by Sex and Age Group | `gn_level_population_by_sex_and_age_group.xlsx` | Administrative identifiers, names, total population, male and female counts; broad-age controls for validation | Marked Provisional |
| GN-level Population by Five Year Age Group | `gn_level_population_by_five_year_age_group_cph_2024.xlsx` | Twenty age counts and source total | Final/provisional status not explicitly stated |

Official source and reference pages:

- [DCS Census of Population and Housing 2024](https://www.statistics.gov.lk/Population/StaticalInformation/CPH2024/)

- [DCS administrative division codes](https://www.statistics.gov.lk/qlink/AdminDivCode)

- [DCS Western Province code list](https://www.statistics.gov.lk/qlink/AdminDivCode/Western)

- [DCS North Central Province code list](https://www.statistics.gov.lk/qlink/AdminDivCode/NorthCentral)

- [DCS Eastern Province code list](https://www.statistics.gov.lk/qlink/AdminDivCode/Eastern)

Administrative references support identification and name corrections only; all population and age observations in this workbook relate to Census 2024.

Original downloads should be retained separately because DCS may update files at the same URL. No unverified publication date is assigned to the source releases here.

# National summary

| Metric | Value |
| - | -: |
| Total population | 21,781,800 |
| Male population | 10,512,344 |
| Female population | 11,269,456 |
| Male share | 48.26% |
| Female share | 51.74% |
| Males per 100 females | 93.28 |

Counts are sums of GN records. Percentages and sex ratio are derived national metrics rounded to two decimal places. A `sex_ratio` column is **not** stored in the 39-column worksheet.

# Data dictionary

## Administrative and identification fields

Codes are identifiers and must remain **text**, even when they contain only digits. Preserve leading zeros.

| Column | Type | Meaning |
| - | - | - |
| `gn_id` | String | Unique project key built from official code components, for example `LK/11/03/005`. |
| `country_code` | String | Constant `LK`. |
| `census_year` | Integer | Constant `2024`. |
| `province_code` | String | One-digit province code, for example `1`. |
| `province_name` | String | English province name carried from the source. |
| `district_code` | String | Two-digit province-and-district code, for example `11`. |
| `district_name` | String | English district name carried from the source. |
| `ds_code` | String | Two-digit DS component within a district, for example `03`; not globally unique. |
| `ds_name` | String | English DS name carried from the source. |
| `gn_code` | String | Three-digit GN component within a DS division, for example `005`; not globally unique. |
| `gn_name` | String | Cleaned display name, including the documented corrections below. |
| `gn_number` | Nullable string | Administrative GN number as supplied; may contain letters, spaces, or slashes. Missing in 55 records. |
| `ds_id` | String | Unique project DS key, for example `LK/11/03`. |
| `district_id` | String | Unique project district key, for example `LK/11`. |
| `province_id` | String | Unique project province key, for example `LK/1`. |

The slash-separated IDs are project-generated keys, not a new official numbering system. `gn_number` and `gn_code` are different identifiers.

## Population fields

| Column | Type | Meaning |
| - | - | - |
| `total_population` | Integer | Total population recorded in the population source. A recorded zero alone does not establish why no population was reported. |
| `male` | Integer | Male population recorded in the population source. |
| `female` | Integer | Female population recorded in the population source. |
| `five_year_total` | Integer | Total supplied by the five-year age source for 14,003 matched records; filled with zero for the five documented missing age records. Equals the sum of the twenty age columns in this workbook. |

## Five-year age fields

All age fields are nonnegative integer counts for **both sexes combined**. Age limits are inclusive. `age_95_plus` is an open-ended group.

| Column | Age range |
| - | - |
| `age_00_04` | 0–4 |
| `age_05_09` | 5–9 |
| `age_10_14` | 10–14 |
| `age_15_19` | 15–19 |
| `age_20_24` | 20–24 |
| `age_25_29` | 25–29 |
| `age_30_34` | 30–34 |
| `age_35_39` | 35–39 |
| `age_40_44` | 40–44 |
| `age_45_49` | 45–49 |
| `age_50_54` | 50–54 |
| `age_55_59` | 55–59 |
| `age_60_64` | 60–64 |
| `age_65_69` | 65–69 |
| `age_70_74` | 70–74 |
| `age_75_79` | 75–79 |
| `age_80_84` | 80–84 |
| `age_85_89` | 85–89 |
| `age_90_94` | 90–94 |
| `age_95_plus` | 95 and older |

The worksheet has **15 identification fields + 4 population fields + 20 age fields = 39 columns**.

# Preparation and documented exceptions

## Code-based merge

The two source tables were joined using district code + DS code + GN code, represented by `gn_id`. Name-only and fuzzy joins were not used.

All 14,008 population-source GN records were retained. The age source supplied 14,003 matching GN records, with no unmatched age-only keys. Source subtotal rows were excluded from the GN-level output.

## Broad-age columns

Redundant broad summaries such as `age_00_14`, `age_15_59`, and `age_65_plus` were removed from the working table. One `age_60_64` column remains as a required five-year age band; its duplicate broad-summary copy was removed. There are no duplicate column names.

This reduces redundant storage. It does not make every age range recoverable from five-year bins.

## Missing age records filled with zero

The population input recorded zero total, male, and female values for the following five GN records. Their records were absent from the five-year age input. The cleaned workbook fills the twenty age fields and `five_year_total` with zero.

| GN ID | Display name |
| - | - |
| `LK/41/12/185` | Myliddyththurai South |
| `LK/41/12/220` | Palaly North West |
| `LK/41/12/225` | Palaly West |
| `LK/51/10/025` | Kallichchai |
| `LK/72/10/065` | Alinchipothana |

These are **project-filled age values**, not twenty age observations supplied by DCS. The reason for the population-source zero has not been established for each GN by this validation. Do not label the five divisions as confirmed uninhabited areas.

The worksheet does not retain a row-level imputation flag. This table and the [central exception register](../../metadata/data_exceptions.csv) document the affected records; applications should maintain an equivalent lookup or flag when importing the data. Do not infer the exception set by testing whether an individual age cell is zero, because genuine published zero age counts occur elsewhere.

## Text cleanup and name corrections

| GN ID | Source issue | Display name used |
| - | - | - |
| `LK/52/15/030` | Carriage-return artifact, line break, and trailing fragment `Nawagamp` | Nawagampura |
| `LK/52/21/050` | Carriage-return artifact and line break | Pandiruppu 02 |
| `LK/13/21/190` | Population source: Pothupitiya North; age source: Kuda Waskaduwa South | Kuda Waskaduwa South |
| `LK/71/51/120` | Population source: Perimiyankulama; age source: Pindikulama | Paindikulama |

The Western Province DCS code list associates GN component `190` with **Kuda Waskaduwa South**, GN number `710A`. The North Central Province list associates component `120` with **Paindikulama**, GN number `554`.

The consolidated DCS administrative list also carries the conflicting name **Perimiyankulama** for `7151120`. The chosen display name is supported by the provincial code list, but this README does not constitute a formal DCS amendment or confirmation of the 2024 source discrepancy.

Population and age counts were preserved during name corrections. Matching counts between sources support numeric reconciliation, not independent proof of a name's correctness.

Original raw-name fields and audit sheets are not present in this compact workbook. Retain original source files and this correction register to preserve traceability.

# Validation results

The documented workbook was read programmatically using Python and compared with both supplied source workbooks. These results are a snapshot of the uploaded workbook reviewed on **26 November 2026**.

| Check | Result |
| - | - |
| GN records and columns | 14,008 records; 39 columns |
| Unique GN IDs | 14,008 |
| Duplicate GN IDs / duplicate complete rows | 0 / 0 |
| Duplicate headers | 0 |
| Missing or extra GN records compared with population input | 0 / 0 |
| Identifier format and parent-key consistency errors | 0 |
| Conflicting parent/name mappings for the same administrative ID | 0 |
| Invalid, negative, or non-integral population/age values | 0 |
| Missing values in population fields and twenty age fields | 0 |
| Rows failing male + female = total_population | 0 |
| Rows failing sum of twenty age groups = total_population | 0 |
| Rows failing five_year_total = sum of twenty age groups | 0 |
| Differences in total, male, or female counts against population input | 0 |
| Differences in supplied age counts for 14,003 matched records | 0 |
| Differences against the four broad-age controls in population input | 0 |
| Age-source subtotals checked | 340 DS + 25 district + 1 country = 366 |
| Age-source subtotal value comparisons | 366 × 21 = 7,686; no discrepancies |
| Text containing inspected carriage-return artifacts, line breaks, tabs, leading/trailing spaces, or double spaces | 0 |
| Missing administrative GN numbers | 55 |

For each subtotal, the 21 compared values were its total plus twenty age bands. Province age totals can be derived from GN records, but no separate province age control table was checked in this validation.

This is source reconciliation and internal consistency checking. It is **not** a claim that every GN value was independently verified against every table in the DCS Final Report, or that all source files belong to one confirmed final release.

# Aggregation and dashboard rules

1. Use `gn_id` for GN records and the appropriate parent ID for higher-level grouping. Sum only GN rows.

2. Compute total, male, female, and age counts by summing their respective columns. Recalculate percentages and ratios from aggregated counts.

3. Return `null` or “Not applicable” when a percentage denominator is zero. Sex ratio is undefined when female population is zero; do not represent it as zero.

4. Preserve the five zero-filled exceptions in application metadata and display their source limitation when selected.

5. Distinguish places with the same name using their administrative IDs and, where available, GN numbers. Names are not unique, including within some DS divisions.

6. Keep codes as text when exporting to CSV/JSON or importing into a database. Do not lose the leading zeros in `ds_code` or `gn_code`.

Derived measures:

```text
male_percentage   = 100 × male / total_population
female_percentage = 100 × female / total_population
sex_ratio         = 100 × male / female
```

Apply the denominator rules above before evaluating these expressions.

Broad-age groups can be reconstructed without approximation when their limits align with the stored bands:

- **0–14:** age_00_04 + age_05_09 + age_10_14.

- **15–59:** sum age_15_19 through age_55_59.

- **15–64:** sum age_15_19 through age_60_64.

- **60+:** sum age_60_64 through age_95_plus.

- **65+:** sum age_65_69 through age_95_plus.

Ranges such as **18–35** cannot be calculated exactly from these groups. Ages within `95+` cannot be separated. Do not estimate such ranges without explicitly labelling and documenting a separate estimation method.

# Known limitations and project scope

**Missing GN numbers:** 55 `gn_number` values are absent, covering the 35 Colombo DS records and 20 Thimbirigasyaya DS records. These missing values were retained from the population input and must not be replaced by zero or by `gn_code`.

**No map geometry:** the workbook contains no boundaries. Province, district, DS, and GN geometries must be sourced separately, aligned to the Census administrative coverage, and tested for missing joins, duplicate keys, changed boundaries, and coding differences. A boundary-to-data join has not been validated by the workbook checks above.

**No age-by-sex cross-tabulation:** male and female totals are available, but age counts combine both sexes. A GN-level male/female population pyramid cannot be constructed from this workbook alone.

**Display-name review:** the two cross-source name corrections are documented above. Their source conflicts should remain in the project audit trail.

**Release provenance:** the input labelled Provisional remains such in this derivative's provenance. Removing source-status columns does not establish a final-release status.

The data supports population cards, sex distribution, official five-year age charts, area comparisons, tables, search, and hierarchy rollups. Map features additionally depend on a verified boundary dataset.

# Citation and maintenance

Suggested attribution:

> Department of Census and Statistics (DCS), Sri Lanka. Census of Population and Housing 2024: GN-level Population by Sex and Age Group and GN-level Population by Five Year Age Group. Cleaned and combined for the Sri Lanka Population Explorer project; preparation and validation documented 26 November 2026. Includes five documented zero-filled age records and reference-based name corrections.

Link to the [official CPH 2024 source page](https://www.statistics.gov.lk/Population/StaticalInformation/CPH2024/). Describe the downloadable workbook as a **project-prepared derivative**, and retain the release-status qualification above. Do not attribute project cleaning or imputations to DCS.

For updates, preserve the original downloads, record their download dates and checksums, rerun identifier, count, and hierarchy checks, review the exception register, and update this documentation. Source updates may change more than the national total.

A concise source label for the dashboard is:

```text
Census 2024 — project-prepared GN dataset
DCS population source marked Provisional; five-year age release status not explicitly stated.
Five GN age records were filled with zero; see dataset notes.
```
