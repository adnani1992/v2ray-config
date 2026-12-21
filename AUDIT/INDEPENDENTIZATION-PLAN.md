# V2Ray Config: independentization audit

Date: 2026-12-21
Audit branch: work/independent-audit-2026-12-21
Baseline: backup/pre-independent-2026-12-21

## Scope and safety
This document records findings only. No runtime configuration, subscription payload, workflow, default branch, or deployed service was changed. The backup branch remains the rollback point.

## Verified findings
- README claims that the repository refreshes configurations every 10 minutes.
- The README subscription URL points to a different owner's repository: mostafasadeghifar/v2ray-config, not this repository.
- The inspected process/main.py downloads raw text from AzadNetCH/Clash at V2Ray.txt and writes it to ../config_file.txt.
- The inspected script does not check HTTP status, validate that the response contains usable V2Ray links, deduplicate entries, or enforce a minimum result count before writing.
- The inspected script appends a random digit to the output. This is not a validity check.
- Git push code in the inspected script is commented out.
- The guessed .github/workflows/update.yml path was not found. The actual workflow inventory still needs a complete tree inspection before confirming whether any scheduled automation exists.
- The contents of config_file.txt are subscription data and must not be copied into audit logs or public reports.

## Risks
1. The published subscription URL does not serve this repository's config_file.txt.
2. The 10-minute refresh claim is not yet substantiated by the inspected code.
3. An upstream source outage or malformed response could replace the current config with invalid/empty content.
4. The upstream source and its reuse terms need review before redistribution.

## Safe implementation sequence
1. Inventory all repository paths and actual GitHub Actions workflows.
2. Confirm upstream source provenance, availability, and reuse terms.
3. Implement a separate generator on a non-production branch with timeout, status validation, protocol/link validation, deduplication, minimum-count guard, and atomic output.
4. Add a scheduled workflow only after validating GitHub Actions permissions and rate limits. Keep manual dispatch for recovery.
5. Generate a candidate subscription artifact and test it without overwriting the existing published file.
6. Only after a successful client import test, propose switching the subscription URL.

## Acceptance checks
- A failed fetch never overwrites the last known-good output.
- Every output line is validated and duplicates are removed.
- The workflow's actual schedule is visible and documented.
- The subscription URL resolves to this repository's own artifact.
- No secrets or private subscription values are committed.
