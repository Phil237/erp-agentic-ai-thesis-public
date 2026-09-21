# SLR Screening Procedure v0.1 — Draft for Supervisor Review

**Status:** Draft; main screening has NOT started  
**Evidence window:** 2020–2026  
**Unit of screening:** publication/report, with companion reports linked to the same underlying study where identifiable

## 1. Screening sequence

1. Record consolidation and deduplication
2. Title/abstract screening
3. Full-text eligibility assessment
4. Final inclusion and RQ assignment

## 2. Master-record structure

Every retrieved record will receive a stable internal record ID and retain source/database, search stream/subquery, search date, bibliographic metadata, DOI/persistent identifier, retrieval/full-text location, duplicate status, screening decisions, exclusion reason, RQ contribution, quality-appraisal status and reviewer notes.

Records from citation chaining or supplementary sources will retain their discovery route rather than being merged invisibly into database retrieval.

## 3. Deduplication

Deduplicate in this order:

1. exact DOI/persistent identifier;
2. exact normalized title plus publication year;
3. manual comparison of title, authors, venue and year for remaining probable duplicates.

Where multiple reports describe the same underlying study, link them rather than counting them as independent evidence where the relationship can be established.

## 4. Title/abstract screening

Decisions:

- **Include — proceed to full text**
- **Exclude**
- **Unclear — proceed to full text**

Exclude at this stage only when the reason is sufficiently clear from the available information.

Controlled reasons:

- T1 — no meaningful ERP/enterprise-system context
- T2 — no process-level agility/adaptation/flexibility/reconfiguration relevance
- T3 — wrong agility domain
- T4 — technology/capability incidental to the phenomenon
- T5 — outside evidence window / no approved foundational exception
- T6 — clearly ineligible publication type
- T7 — duplicate/companion record
- T8 — other clearly documented reason

## 5. Full-text screening

Primary exclusion reasons:

- F1 — ERP/enterprise context insufficient
- F2 — process-agility phenomenon insufficient
- F3 — wrong unit/outcome of agility
- F4 — capability/technology not materially connected to the phenomenon
- F5 — organisational/environmental/relational mechanism not connected to the phenomenon
- F6 — publication type outside protocol
- F7 — language/full-text accessibility rule not satisfied
- F8 — outside evidence window / no approved exception
- F9 — duplicate or companion report
- F10 — insufficient information after reasonable retrieval attempt
- F11 — other documented eligibility failure

For S3/S4 sensitivity records, also record route-specific flags where applicable:

- S3-NF — not meaningfully FaaS/serverless
- S4-NA — not meaningfully Agentic AI/autonomous-agent evidence
- S4-HI — historical/intelligent-agent usage without contemporary Agentic AI relevance

These flags supplement, rather than replace, the primary eligibility reason.

## 6. Eligibility decision rule

A study enters the core SLR corpus only when it satisfies the final inclusion criteria and contributes materially to at least one of RQ1–RQ3.

Search-stream membership alone never establishes eligibility. A study may contribute to multiple RQs.

## 7. Screening calibration

After supervisor clearance and before full main screening, conduct a calibration set of approximately 20–30 records representing S1, S2, S3c, S4c and S5. Apply the criteria, inspect ambiguities, freeze the exclusion taxonomy/decision rules and record any protocol amendment before continuing.

This calibration is methodological preparation, not evidence for the final findings.

## 8. Single-reviewer transparency

Because the thesis is being conducted by one researcher, screening and appraisal will be performed by the researcher. To reduce decision drift:

- freeze criteria and exclusion taxonomy before main screening;
- retain ambiguous records for full-text assessment rather than prematurely excluding them;
- use a documented calibration set;
- re-screen a subset after an interval as an internal consistency check;
- version all protocol changes.

The absence of independent dual-reviewer agreement will be reported as a methodological limitation.

## 9. PRISMA accounting

Preserve counts for records identified by each formal search, supplementary discovery/citation chaining, duplicates removed, records screened, title/abstract exclusions, full-text reports sought, reports not retrievable, full-text exclusions by primary reason, and included studies/reports.

These counts will feed the PRISMA 2020 flow diagram.
