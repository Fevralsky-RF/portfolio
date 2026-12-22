# External component audit - 2026-12-23

Repositories inspected via GitHub API and source files (not executed):

| Candidate | Source | Findings | Decision |
|---|---|---|---|
| GosPlanBot | https://github.com/turvd/GosPlanBot | Python 3.9+ stdlib, GosPlan test/prod, retries/backoff, pagination cap 1100, journal resume; search defaults are specialized for radiotherapy. No GitHub license metadata. | **Reference only** pending explicit reuse permission/license; write independent generic adapter. |
| Qastger tender-monitoring-n8n | https://github.com/Qastger/tender-monitoring-n8n | Real n8n workflow JSON, Postgres schemas, monitoring; stage4 has hardcoded 10k–200k RUB and niche-specific KTRU/region filters, hardcoded Google Sheet ID and credential references; NOT market-wide. No GitHub license metadata. | **Reference only**; do not import workflow verbatim; reimplement general orchestration. |

## Key engineering decisions
- Neither repository has a declared license in GitHub API metadata. Public visibility does not grant redistribution rights. Obtain author permission or a suitable license before copying code or workflows.
- The GosPlan API test environment is documented by upstream as 10 requests/minute/IP; production key required since Aug 2026. These are upstream claims and need a live validation.
- GosPlan pagination is limited to 100 per page and about 1100 per filter window. Split by day/region and track truncated slices. A single query cannot establish complete market coverage.
- Qastger stage4 is a **targeted niche monitor**, not a whole-market collector. Its hardcoded price, region, and KTRU constraints conflict with our requirement to ingest widely and filter downstream.
- Keep provider-specific parsing behind adapters, raw payloads and coverage metrics. Treat partial response / HTTP 429 as failures, not zero tenders.
- Do not publish production credentials, supplier data or raw confidential documents in this public repo.

## Next acceptance milestone
1. Implement independently authored provider adapter for GosPlan response shape.
2. Unit test using synthetic data, then test GosPlan test endpoint when network access exists.
3. Implement bounded paginated day-by-day collection with coverage and truncation reporting.
4. Only then add n8n scheduler and PostgreSQL migration.

**Current status:** source reviewed, no live API requests performed. Local container network cannot resolve github.com; GitHub connector read worked. No third-party source code has been copied into this repository.
