# Changelog

This file records project changes, not DCS publication versions.

## [Unreleased]

### Added

- Six prepared census datasets in paired CSV/XLSX formats: four district tables, one DS table and one GN table.
- Dataset catalog, source inventory (including SHA-256 hashes), data dictionary and 113-entry exception register.
- Repository README, preparation methodology, naming conventions and citation template.

### Changed

- Organized processed datasets and original source files into separate geographic-level directories.
- Standardized CSV integer formatting and shared field names; preserved original count values as intended by the preparation process.
- Updated GN documentation for current filenames and the `total_population` field.

### Known limitations and pending work

- GN population input is provisional; five GN age records are project zero-filled and 55 GN numbers are missing.
- Unresolved cross-level broad-age differences and unverified DS name variants remain documented.
- Additional administrative IDs for A1–A5 are deferred.
- Current local repository validation, redistribution terms, maintainer citation details and publication are pending.

The first planned public release is `v0.1.0`; no release date is asserted. Move these notes into a dated version section only when that release is actually published.
