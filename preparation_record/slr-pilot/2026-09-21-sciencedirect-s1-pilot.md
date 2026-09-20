# ScienceDirect S1 Pilot — 2026-09-21

**Status:** Pilot evidence recorded; S1 not yet frozen  
**Database:** ScienceDirect  
**Interface:** Main ScienceDirect search / Advanced Search  
**Search window shown during pilot:** interface default ranges visible in screenshots (not yet restricted to final 2020–2026 evidence window)  
**Purpose:** Test interface-compatible S1 retrieval, known-item retrieval, and vocabulary/noise before freezing the search.

## 1. Interface-constrained S1 implementation

Because the ScienceDirect interface reports a maximum of 8 Boolean operators, S1 was decomposed into four complete ERP/enterprise-system AND process-agility subqueries:

- SD-S1a — ERP group 1 × agility group 1
- SD-S1b — ERP group 1 × agility group 2
- SD-S1c — ERP group 2 × agility group 1
- SD-S1d — ERP group 2 × agility group 2

This preserves the logical intersection. The four result sets must ultimately be merged and deduplicated before screening.

## 2. Observed result counts

| Subquery | Result count | Screenshot evidence | Initial observation |
|---|---:|---|---|
| SD-S1a | 458 | 2026-09-21 screenshot | Retrieves the historical seed **“Influence of ERP systems on business process agility”** (Seethamraju & Diatha, 2013), confirming known-item retrieval for the core ERP/agility terminology. |
| SD-S1b | 195 | 2026-09-21 screenshot | Retrieves ERP literature using the second process-agility synonym group; visible top result is older ERP implementation literature, indicating the query is not restricted to the final evidence window yet. |
| SD-S1c | 96 | 2026-09-21 screenshot | Retrieves records using the second enterprise-system/ERP group with the first agility group. Visible result includes **“Developing business process agility: Evidence from inter-organizational information systems of airlines and travel agencies”** (2022), which is relevant to process agility but requires eligibility inspection for ERP-specific relevance. |
| SD-S1d | 38 | 2026-09-21 screenshot | Smallest retrieval set. Visible results include older process-adaptation / enterprise-information-system literature; final eligibility and date filtering remain pending. |

## 3. Interpretation

### Known-item retrieval

SD-S1a successfully surfaced the historical seed **“Influence of ERP systems on business process agility”**. This is a useful validation signal because the study was deliberately retained as a pre-2020 terminology seed.

Its publication date does **not** make it part of the primary 2020–2026 evidence corpus automatically. It is a terminology/known-item validation record unless later justified as foundational evidence.

### Date-window status

The screenshots show broad/default year ranges (including years before 2020). This is appropriate for the vocabulary/known-item pilot and should not yet be interpreted as the final SLR retrieval count for the 2020–2026 evidence base.

After the search logic is validated, the final evidence-window filter must be applied consistently and the resulting counts recorded separately.

### Scope/noise signal

The visible results show that the query retrieves broader enterprise-information/process-agility literature, not only papers explicitly using the phrase “ERP-enabled process agility.” This is expected from the deliberately sensitive synonym design.

The pilot should therefore evaluate records for:
1. ERP/enterprise-system relevance;
2. business-process agility/adaptation/flexibility relevance;
3. publication eligibility;
4. whether broader enterprise-information-system records contribute to RQ1–RQ3.

No inclusion decision should be made from title alone.

## 4. Next pilot actions

Before freezing S1:

1. Apply the agreed 2020–2026 evidence-window filter to each subquery and record the filtered counts separately.
2. Check whether the known 2021/2022 ERP/process studies in the seed set are retrieved where ScienceDirect indexes them.
3. Inspect a small, consistent sample of top results from each subquery for precision/noise.
4. Export or otherwise capture the four result sets if ScienceDirect permits, then deduplicate across SD-S1a–SD-S1d.
5. Record any false negatives or missing terminology before revising the concept dictionary.
6. Do not yet treat the four raw counts as a single corpus size; overlap is unknown until deduplication.

## 5. Methodological disposition

**Current conclusion:** The four-query S1 implementation is operationally workable in ScienceDirect and has passed an initial known-item retrieval check. It is not yet frozen because precision, date-filtered counts, overlap, and seed coverage still need to be assessed.

The 2026-09-20 LeapSpace exploratory outputs remain discovery notes only and are not combined with these database retrieval counts.
