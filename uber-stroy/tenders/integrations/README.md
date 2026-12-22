# Tender OS - integration laboratory

Goal: evaluate **GosPlanBot + Qastger/tender-monitoring-n8n + our finance engine** without prematurely merging their code.

## Candidate sources (unverified integrations)
- https://github.com/turvd/GosPlanBot
- https://github.com/Qastger/tender-monitoring-n8n

Do not copy upstream code until its license, dependencies, security and API contract are reviewed. Keep provenance and attribution. Do not commit credentials or tender documents to this public repository.

## Acceptance checks
1. Inspect upstream commit, license and README, pin exact commit hashes.
2. Run each candidate in an isolated environment, with no secrets initially.
3. Confirm real procurement identifiers, dates, law, buyer, region, amount and source URL.
4. Measure market coverage, pagination, rate limits, retries, updates and duplicate rate.
5. Import normalized JSON into `../tender-os/ingest.py`; keep raw snapshots in a private store.
6. Confirm downstream 44-FZ business filter and report true daily shortlist counts.
7. Only then connect finance, document intelligence, and n8n scheduling.

## Local workspace
Suggested Mac Desktop folder: `~/Desktop/Uber-Stroy-Tender-OS/`.
The ChatGPT working container and GitHub repository **cannot create folders on the user's actual Mac desktop** without a local computer connection. Use the bootstrap shell script from the downloadable starter package or run `mkdir -p ~/Desktop/Uber-Stroy-Tender-OS` locally.
