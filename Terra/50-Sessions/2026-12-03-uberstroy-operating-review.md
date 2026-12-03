# UBER STROY — Operating Review / 2026-12-03

**Date:** 2026-12-03  
**Mode:** UBERСТРОЙ CEO MODE  
**Evidence rule:** user-reported field update; do not upgrade verbal interest into an order, declared capacity into verified availability, or gross spread into net profit.

## 1. Operating position — Neimark

- Maxim reports that for approximately two weeks, **3–5 additional workers** have been working at the Neimark site, with Maxim also working alongside them.
- This is the first reported sustained operating period, not merely a planned pilot.
- Exact day-by-day attendance, accepted shifts, invoice/payment records, worker settlements and direct expenses still need to be reconciled in the timecard and finance ledger.
- A customer conversation has produced a potential expansion request of **up to 20 people**.
- The reported delivery picture is not yet fully reconciled: approximately half may be formally employed, while around **6–7 people** may be able to attend the construction site. These figures may describe different groups or stages; the December 4 meeting must define them precisely.
- A meeting with the customer is planned for **2026-12-04**. This is a commercial opportunity, not yet a signed order or confirmed daily roster.

## 2. Partner channel — Alexander Tera

- Alexander Tera, Maxim's former classmate, is asking detailed operating questions: trade mix, headcount by specialty, rates, unit economics and supply capability.
- The quality of questions indicates serious exploration and useful commercial/operating engagement.
- Current status: potential partner / collaborator hypothesis. No equity, formal role, investment, exclusivity or revenue split is agreed.
- Next step: map the operating model and responsibilities around a specific pilot or object before discussing ownership or long-term economics.

## 3. New object pipeline — Max Golovachev

- Max Golovachev has shared approximately **5–7 potential construction objects** for review.
- Status: unqualified leads. For each, verify the site, legal contractor, buyer/decision-maker, payer, actual work package, trade mix, headcount, dates, shift pattern, rate, acceptance, payment terms, site access and HSE requirements.
- Do not spread effort evenly across all leads. Select the top 2–3 by immediacy, buyer access, operational fit, verified workforce and expected contribution margin.

## 4. Specialist work opportunity

- A possible welding / railing and stair restoration job is being inspected with a welder on 2026-12-03.
- Status: inspection and feasibility discussion only. Scope, measurements, materials, welding requirements, access, safety arrangements, estimate, acceptance criteria, warranty and contracting model are not yet confirmed.
- Treat this as a separate work-package opportunity, not as ordinary labour supply. Do not promise price or completion date before the technical inspection and cost estimate.

## 5. CEO assessment

Uber Stroy is moving from a single-site labour-supply test toward a managed workforce operation with several potential customer sites and a developing partner network.

The current strategic asset is not simply a list of workers. It is the emerging ability to:
1. translate site demand into a clear shift/work package;
2. find and verify workers by actual operations and availability;
3. coordinate attendance, replacement and shift acceptance;
4. account for customer billing, supplier payout and direct expenses;
5. learn which suppliers, trades, sites and buyers produce repeatable positive contribution.

The immediate bottleneck is operational control and cash-cycle evidence, not more automation breadth or a large public marketplace.

## 6. Unit-economics discipline

- The previously reported Neimark terms were 3,700 RUB incoming and 3,200 RUB worker payout per worker-shift, implying a 500 RUB gross spread.
- These historical pilot terms must be re-confirmed before use in December forecasts. They do not automatically apply to additional headcount, other roles, other sites or the railing job.
- For every completed shift record: billable amount, supplier payout, additional direct expenses, accepted status, invoiced amount, cash received, date due and actual payment date.
- Report gross spread separately from contribution margin and net profit.
- Before scaling, calculate the cash gap created by payment terms and avoid financing a large workforce from personal cash without a deliberate credit limit and payment protection.

## 7. Decisions and immediate priorities

1. **Anchor account:** retain Neimark as the first operating account. Convert the verbal expansion into a written, quantified schedule and explicit commercial / payment terms.
2. **December 4 meeting:** resolve the exact meaning of 20 requested / half employable / 6–7 available to attend. Agree the first ramp-up cohort, not an unsupported promise for 20 people.
3. **Workforce supply:** build a date-specific roster by person, trade, supplier, rate, availability, qualification evidence and replacement option. Capacity is confirmed only after each person or supplier confirms the dates.
4. **New sites:** qualify the 5–7 leads, then prioritise 2–3. No mobilisation without a buyer, payer, precise scope, legal engagement, site access, HSE and positive contribution.
5. **Alexander Tera:** develop a transparent partner workstream with defined deliverables and economics; do not negotiate equity before roles, contribution and decision rights are tested.
6. **Specialist work:** price the railing/stair package separately after inspection, technical scope, materials, labour hours, risk and acceptance requirements are known.
7. **Automation:** start with worker registry, availability, shift roster / timecard, attendance and replacements, then finance and customer acceptance. Build one reliable end-to-end loop before adding scraping or agent complexity.

## 8. Automation MVP — target operating loop

**System of record:** one controlled worker/order/shift/finance database. n8n orchestrates reminders and updates; Telegram can be the interaction surface; Google Sheets can be a restricted operator dashboard/export during the first release.

Minimum entities:
- Worker: internal ID, name, private phone, supplier, trade/operations, evidence level, rate, availability, status and consent flags.
- Supplier: legal / operating identity, contact, trade mix, date-specific confirmed capacity, payout terms and reliability.
- Customer / site: organisation, site, buyer, payer, accepting person, access/HSE requirements and payment terms.
- Order: work package, roles/quantities, schedule, customer rate, supplier rate, scope, legal basis and status.
- Shift: date, site, roster, check-in/out, actual attendance, task performed, exceptions, replacement, acceptance and evidence.
- Ledger entry: billable shift, supplier payable, direct expense, invoice, due date, cash received and payout status.

First n8n workflows:
- Worker intake with clear notice and consent, followed by human profile approval.
- Availability request and confirmation before each schedule period.
- Shift assignment, confirmation, reminders and no-show escalation.
- Attendance/timecard capture and client/foreman acceptance.
- Daily reconciliation of client receivable, worker payable and direct expenses.
- Weekly dashboard for filled shifts, show-up rate, replacements, contribution per shift, receivables and overdue amounts.

Privacy and access: phone numbers and worker profiles must be access-restricted; collect only fields needed for operations; get appropriate consent / legal basis before storing and sharing personal data. Do not place an unrestricted phone directory or sensitive documents in open group chats.

## 9. Missing facts to reconcile

- Exact shift log for the approximately two weeks at Neimark.
- Confirmed current customer price, supplier payout and shift duration.
- Who is the legal customer / payer and who signs acceptance.
- Actual payment terms, cash received and worker payout history.
- Precise 20 / 10 / 6–7 headcount interpretation.
- Per-person availability and skill evidence for the Neimark expansion.
- Scope, contact and qualification of each of the 5–7 new objects.
- Alexander Tera's desired role, time commitment and specific contribution.

## 10. Next review trigger

Reassess after the December 4 customer meeting and after the first written roster / terms are captured. The next scale decision should be based on confirmed shifts, reliable attendance, accepted work, collected cash and positive contribution margin — not the headline headcount alone.
