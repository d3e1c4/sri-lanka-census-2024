# Step 08 — Automated data validation

From the repository root, install the dependency and run the validator:

```bash
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/validate_data.py
```

The validator is read-only, exits with status 0 when checks pass, and exits with a nonzero status when validation fails. It checks the six current dataset pairs, metadata and known exceptions against the release baseline. This is not a certification of the original DCS figures or a raw-to-clean reproduction pipeline. New releases or datasets may require updating the checks and metadata. Existing documented discrepancies are retained, not silently corrected.

The GitHub Actions workflow runs on push, pull request, or manual dispatch after the repository is uploaded. It permits absent raw files because redistribution permission is not yet verified, but checks the SHA-256 and size of each raw file that is present. Use the local command without `--allow-missing-sources` to require all seven original source files.

Before public release, verify DCS redistribution permissions for both original and processed data. `CITATION.cff` is optional. Remove references to it from README if it is not included.
