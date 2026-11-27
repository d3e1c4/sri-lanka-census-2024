# Data exceptions and discrepancies

Census of Population and Housing 2024 — Sri Lanka

Review date: 2026-11-27. This review uses the previously supplied `sri_lanka_census_2024.zip` (before local restructuring and schema renaming), including its six processed CSV files and GN README. Paths and column names below follow the planned standardized repository schema. The current local repository has not been inspected. This is not an independent validation of all DCS publications.

## Exception register

See [`metadata/data_exceptions.csv`](../metadata/data_exceptions.csv). The register has 113 entries, excluding the header. An entry describes a particular field, record, comparison, or limitation; entries are not a count of distinct affected geographic units.

| Exception | Entries | Treatment |
| --- | ---: | --- |
| District broad-age differences (A1 vs GN) | 12 | Preserve source-specific values; unresolved |
| DS broad-age differences (A5 vs GN, exact name matches only) | 18 | Preserve source-specific values; unresolved |
| Missing GN numbers | 55 | Preserve missing values |
| GN age records filled with zero | 5 | Document project imputation |
| GN name corrections | 4 | Preserve correction audit trail |
| DS name differences | 18 | Candidate pairs only; official mapping deferred |
| Source release-status limitation | 1 | Preserve source qualifications |

The register uses `reference_value` for the A1/A5 count (or documented original text), `observed_value` for the GN aggregate or cleaned value, and `difference_persons` for GN aggregate minus A1/A5 count on numeric cross-level comparisons. Blank cells mean not applicable or missing; they do not mean zero. Exception IDs are local tracking labels, not official geographic codes. The register may be used as a lookup for the five imputed GN records using `gn_id` and `exception_type = zero_filled_age_record`.

## Cross-level population comparisons

- A1 district counts and A5 DS counts aggregated to district level agree for all seven population fields across all 25 districts.
- GN counts aggregated to district level agree with A1 for total, male and female counts in every district. Twelve broad-age comparisons differ across five districts: Colombo, Gampaha, Kandy, Hambantota and Badulla.
- Of 340 A5 DS records, 322 match GN district/DS names exactly. Within those 322 comparisons, 18 broad-age values differ across eight DS divisions. The other 18 DS records require a verified geographic crosswalk before comparison; their candidate matches in the register are not certified mappings.
- All seven national counts agree between A1, A5 and GN aggregates. National population is 21,781,800. Agreement at national level does not establish agreement at lower levels.

Broad-age groups were reconstructed from the GN five-year columns by summing age_00_04 through age_10_14 for age_00_14, age_15_19 through age_55_59 for age_15_59, age_60_64 alone, and age_65_69 through age_95_plus for age_65_plus. All count strings were parsed as integers after removing thousands separators. District-level comparisons used district names; DS-level comparisons used exact (district, DS) name pairs.

Do not overwrite the source-specific age counts to force reconciliation. The cause of the discrepancies is not established. For district and DS analyses, prefer the corresponding level's table; when aggregating GN data, label the result as GN-derived. Do not combine overlapping geographic totals in one sum.

## GN source exceptions

The archived GN README documents 55 missing GN numbers (35 Colombo DS records and 20 Thimbirigasyaya DS records), five absent age-input records filled with zero by the project, and four display-name corrections. The corresponding cleaned CSV values were checked in this review. Original source absence and the name correction rationale are documented in the prior GN README; external administrative reference lists were not rechecked here.

The five zero-filled GN records have zero total population, male and female counts in the supplied processed data. These age values were not reported age observations, according to the GN README. They do not establish that the areas are officially uninhabited. Do not infer an imputation from an arbitrary zero age count. Keep the register alongside the dataset.

GN numbers must remain nullable strings. Geographic codes must retain leading zeros. Administrative ID enrichment for A1–A5 and verification of DS name variants are intentionally deferred.

## Source provenance and limitations

The GN README identifies the population source as Provisional and states that the five-year age source does not explicitly identify its release status. Do not characterize the derivative as a confirmed final DCS release. See [DCS Census 2024](https://www.statistics.gov.lk/Population/StaticalInformation/CPH2024/) for the official source collection. This review does not establish redistribution permission.

Age counts combine both sexes; the supplied population tables cannot yield exact age-by-sex cross-tabulations. Age ranges not aligned with the published age bands cannot be calculated exactly. These datasets do not contain map boundaries. For zero population denominators, report undefined ratios or percentages as null/not applicable.

## Maintenance

Keep original source files unchanged. After any dataset update, rerun numeric and hierarchy checks, repeat cross-level comparisons, review the register and update this document. Reconcile names only using verified administrative references. Document any additional transformations and release-status changes. No dataset values were modified during this review.
