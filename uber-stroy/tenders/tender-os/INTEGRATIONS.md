# Интеграции и границы автономности

## MVP data flow
Provider (licensed official API / manual export) → normalized tender JSON → screener.py → document parser → finance.py → manual committee → CRM.

## Provider evaluation (not yet verified or connected)
- ГосПлан: https://wiki.gosplan.info/Home
- TenderGuru: https://www.tenderguru.ru/api/documentation
- Saby: https://saby.ru/tenders_api
- ЕИС: https://zakupki.gov.ru/

**Do not claim live tender coverage** before authenticated API calls, pagination, rate-limit and completeness tests. Do not scrape past CAPTCHAs or bypass access restrictions.

## Tender record
Required: id, title, region, price_rub, deadline, source_url.
Recommended: source, published_at, law, customer_inn, OKPD2, attachments, source_version, fetched_at, currency, VAT treatment.

## Approval gates
1. Screening is NOT investment approval.
2. Missing deadlines or ambiguous amounts → REVIEW.
3. No bid, price reduction, signing, bank guarantee, or financial commitment without human approval.
4. Store credentials outside the public GitHub repository.

## Next technical tasks
- Provider adapters with cursor pagination, retries, dedup and source attribution.
- PostgreSQL tender + tender_versions + source_documents + quotes + decisions.
- XLSX/DOCX extraction with per-cell/per-paragraph provenance.
- n8n workflow calling deterministic screening and underwriting services.
- Test against 30 historical tender outcomes before any unattended action.
