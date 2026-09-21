# ScienceDirect S1 Pilot — 2026-09-21

**Status:** Pilot evidence recorded; S1 not yet frozen  
**Database:** ScienceDirect  
**Interface:** Main ScienceDirect search / Advanced Search  
**Pilot date filter:** 2020–2027 (as applied by the user; 2027 is future relative to the current 2026 pilot date and should be checked/standardised before final protocol freeze)  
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
| SD-S1d | 38 | 2026-09-21 screenshot | Smallest retrieval set. Visible results include older process-adaptation / enterprise-information-system literature; the screenshot was taken before the 2020–2027 filter was applied. |

## 3. Interpretation

### Known-item retrieval

SD-S1a successfully surfaced the historical seed **“Influence of ERP systems on business process agility”**. This is a useful validation signal because the study was deliberately retained as a pre-2020 terminology seed.

Its publication date does **not** make it part of the primary 2020–2026 evidence corpus automatically. It is a terminology/known-item validation record unless later justified as foundational evidence.

### Date-window status

The user subsequently applied a **2020–2027** year filter and recorded the following counts: **SD-S1a = 245; SD-S1b = 99; SD-S1c = 44; SD-S1d = 19**.

These are the current date-filtered pilot counts. They should not yet be treated as the final SLR corpus size because the four result sets may overlap and because the protocol currently defines the primary evidence window as **2020–2026**. The 2027 endpoint appears to have been selected by the interface/user during the pilot; before protocol freeze, standardise the final endpoint to the agreed study period and document the reason.

The historical seed retrieval and the date-filtered retrieval should remain separately documented.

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

1. Standardise the final evidence-window endpoint (the user applied 2020–2027 in the pilot; the working protocol currently states 2020–2026) and rerun counts if necessary.
2. Check whether the known 2021/2022 ERP/process studies in the seed set are retrieved where ScienceDirect indexes them; the user did not find the listed seed studies in the inspected result sets.
3. Inspect the attached sample PDFs for relevance/noise and classify them against the scope boundaries.
4. Export or otherwise capture the four result sets if ScienceDirect permits, then deduplicate across SD-S1a–SD-S1d.
5. Record any false negatives or missing terminology before revising the concept dictionary.
6. Do not yet treat the four date-filtered counts as a single corpus size; overlap is unknown until deduplication.

## 5. Methodological disposition

**Current conclusion:** The four-query S1 implementation is operationally workable in ScienceDirect and has passed an initial known-item retrieval check. The date-filtered pilot counts are **245 / 99 / 44 / 19** for 2020–2027. The listed contemporary seed studies were not found in the inspected result sets, so seed coverage requires investigation. The attached sample PDFs must be assessed before S1 is frozen.

The 2026-09-20 LeapSpace exploratory outputs remain discovery notes only and are not combined with these database retrieval counts.


## Known-item retrieval follow-up — 2026-09-21

The user independently searched three contemporary seed studies by title/author in ScienceDirect and could not locate them:

- Jesus & Lima (2021), *Business Processes Reconfiguration Through the Implementation of an Enterprise Resource Planning System* — located externally via Google/Google Scholar/ResearchGate; the supplied article cover identifies Journal of Applied Engineering Science, 19(2), 488–497, DOI 10.5937/jaes0-27393, and displays Scopus indexing.
- Syamil et al. (2022), *The Positive Impact of ERP Usage on Business Process Outcomes and Organizational Agility* — located externally via ResearchGate, Academia.edu and other web sources.
- Wang, Xu & She (2022/2023), *Effect of cloud-based information systems on the agile development of industrial business process management* — located externally via ResearchGate.

### Interpretation

These checks establish that the papers exist, but their absence from ScienceDirect search results does **not** constitute a ScienceDirect search failure. The papers may be outside ScienceDirect's indexed journal/content coverage even when a paper is indexed by Scopus or discoverable through Google Scholar.

The Jesus & Lima cover is particularly useful as a reminder that **Scopus indexing and ScienceDirect indexing are distinct coverage questions**. The cover's Scopus logo should not be interpreted as evidence that the article is searchable in ScienceDirect.

Therefore, the three studies should remain **known-item validation seeds for the overall SLR search architecture**, but they should not be used as a reason to modify the ScienceDirect S1 query unless their ScienceDirect indexing/searchability is independently established.

The next validation target is the database for which they are expected to be indexed (especially Scopus, once institutional access is resolved).