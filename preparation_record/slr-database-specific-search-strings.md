# Database-Specific SLR Search Strings — Draft v0.2

**Phase:** 2 — SLR Design  
**Status:** Draft for pilot and supervisor review; not frozen  
**Evidence window:** 2020–2026  
**Database entitlement status:** ScienceDirect accessible for formal searching; Scopus full institutional access **not verified**; EBSCO unavailable for current operational use; Academic Complete confirmed as supplementary source  
**Formal database:** ScienceDirect  
**Supplementary sources:** Academic Complete, scholarly discovery and citation chaining

## 1. Purpose

This file translates the approved working concept blocks into database-specific draft strings for the first search pilot.

These are draft strings, not the final frozen SLR searches. The pilot must test whether they retrieve known relevant studies, whether they create unacceptable false positives, and whether important terminology is missed.

The search architecture remains multi-stream:

- S1 — core phenomenon / RQ1
- S2 — technological capability / RQ2
- S3 — FaaS/serverless / RQ2
- S4 — Agentic AI / RQ2
- S5 — organisational/environmental/relational mechanisms / RQ3
- S6 — citation chaining / supplementary retrieval

---

# 2. Scopus

## 2.1 Scopus field strategy

Use TITLE-ABS-KEY(...) for the principal text search because Scopus defines this field as title + abstract + keyword content.

Use the publication-year filter/query only after the conceptual retrieval has been inspected. The pilot should initially be run without the final date restriction so that known pre-2020 terminology seeds can be checked. The final review window will remain 2020–2026, with justified foundational exceptions.

Scopus supports Boolean operators and proximity operators such as W/n and PRE/n. The initial pilot deliberately avoids complex proximity logic so that the first test isolates vocabulary performance.

## 2.2 S1 — Core phenomenon / RQ1

Draft Scopus query:

    TITLE-ABS-KEY(
      (
        "enterprise resource planning"
        OR ERP
        OR "ERP system*"
        OR "enterprise system*"
        OR "enterprise information system*"
        OR "cloud ERP"
        OR "cloud-based ERP"
        OR "ERP-enabled"
      )
      AND
      (
        "business process agility"
        OR "process agility"
        OR "business process flexibility"
        OR "process flexibility"
        OR "process adaptability"
        OR "business process adaptability"
        OR "process reconfiguration"
        OR "business process reconfiguration"
        OR "process adaptation"
        OR "business process adaptation"
        OR "dynamic process*"
        OR "agile process*"
      )
    )

Purpose: Establish the core ERP/enterprise-system + process-agility corpus and vocabulary.

Pilot check: Pay particular attention to records retrieved because of the acronym ERP. Do not remove it automatically; assess false positives first.

## 2.3 S2 — Technological capability / RQ2

    TITLE-ABS-KEY(
      (
        "enterprise resource planning"
        OR ERP
        OR "ERP system*"
        OR "enterprise system*"
        OR "enterprise information system*"
        OR "cloud ERP"
        OR "cloud-based ERP"
        OR "ERP-enabled"
      )
      AND
      (
        "business process agility"
        OR "process agility"
        OR "business process flexibility"
        OR "process flexibility"
        OR "process adaptability"
        OR "business process adaptability"
        OR "process reconfiguration"
        OR "business process reconfiguration"
        OR "process adaptation"
        OR "business process adaptation"
        OR "dynamic process*"
        OR "agile process*"
      )
      AND
      (
        "technological capability"
        OR "IT capability"
        OR "digital capability"
        OR integration
        OR interoperability
        OR modularity
        OR extensibility
        OR composability
        OR API
        OR "application programming interface"
        OR "service-oriented architecture"
        OR microservice*
        OR "event-driven"
        OR automation
        OR orchestration
        OR "real-time"
        OR "cloud computing"
      )
    )

Purpose: Supplement S1 with studies that explicitly discuss technological capabilities or architectures.

Caution: This stream is intentionally secondary to S1 because terms such as integration, automation, and real-time can create noise.

## 2.4 S3 — FaaS/serverless / RQ2

Primary sensitivity search:

    TITLE-ABS-KEY(
      (
        "enterprise resource planning"
        OR ERP
        OR "ERP system*"
        OR "enterprise system*"
        OR "enterprise information system*"
        OR "cloud ERP"
        OR "cloud-based ERP"
        OR "ERP-enabled"
      )
      AND
      (
        "business process agility"
        OR "process agility"
        OR "business process flexibility"
        OR "process flexibility"
        OR "process adaptability"
        OR "business process adaptability"
        OR "process reconfiguration"
        OR "business process reconfiguration"
        OR "process adaptation"
        OR "business process adaptation"
        OR "dynamic process*"
        OR "agile process*"
      )
      AND
      (
        "function as a service"
        OR FaaS
        OR serverless
        OR "serverless computing"
        OR "cloud function*"
        OR "function-based computing"
      )
    )

Sparse-retrieval sensitivity variant:

    TITLE-ABS-KEY(
      (
        "enterprise resource planning"
        OR ERP
        OR "ERP system*"
        OR "enterprise system*"
        OR "enterprise application*"
      )
      AND
      (
        "function as a service"
        OR FaaS
        OR serverless
        OR "serverless computing"
        OR "cloud function*"
        OR "function-based computing"
      )
      AND
      (
        workflow*
        OR "business process*"
        OR integration
        OR API
        OR orchestration
        OR automation
      )
    )

Purpose: Test whether FaaS/serverless evidence exists at the ERP/enterprise-process boundary without making process-agility terminology mandatory.

Boundary: A technical FaaS paper without meaningful ERP/enterprise-process relevance remains outside the core corpus.

## 2.5 S4 — Agentic AI / RQ2

Primary sensitivity search:

    TITLE-ABS-KEY(
      (
        "enterprise resource planning"
        OR ERP
        OR "ERP system*"
        OR "enterprise system*"
        OR "enterprise information system*"
        OR "cloud ERP"
        OR "cloud-based ERP"
        OR "ERP-enabled"
      )
      AND
      (
        "business process agility"
        OR "process agility"
        OR "business process flexibility"
        OR "process flexibility"
        OR "process adaptability"
        OR "business process adaptability"
        OR "process reconfiguration"
        OR "business process reconfiguration"
        OR "process adaptation"
        OR "business process adaptation"
        OR "dynamic process*"
        OR "agile process*"
      )
      AND
      (
        "agentic AI"
        OR "agentic artificial intelligence"
        OR "AI agent*"
        OR "artificial intelligence agent*"
        OR "autonomous AI"
        OR "autonomous agent*"
        OR "intelligent agent*"
        OR "AI-driven autonom*"
        OR "goal-directed agent*"
      )
    )

Contemporary enterprise-process sensitivity variant:

    TITLE-ABS-KEY(
      (
        "enterprise resource planning"
        OR ERP
        OR "ERP system*"
        OR "enterprise system*"
        OR "enterprise application*"
      )
      AND
      (
        "agentic AI"
        OR "agentic artificial intelligence"
        OR "AI agent*"
        OR "autonomous AI"
        OR "autonomous agent*"
        OR "AI-driven autonom*"
        OR "goal-directed agent*"
      )
      AND
      (
        workflow*
        OR "business process*"
        OR orchestration
        OR automation
        OR "enterprise application*"
      )
    )

Important: intelligent agent* is retained for sensitivity testing because it is historically broad. Records using the term must be inspected carefully for contemporary Agentic AI relevance.

## 2.6 S5 — Mechanisms/context / RQ3

Primary targeted search:

    TITLE-ABS-KEY(
      (
        "enterprise resource planning"
        OR ERP
        OR "ERP system*"
        OR "enterprise system*"
        OR "enterprise information system*"
        OR "cloud ERP"
        OR "cloud-based ERP"
        OR "ERP-enabled"
      )
      AND
      (
        "business process agility"
        OR "process agility"
        OR "business process flexibility"
        OR "process flexibility"
        OR "process adaptability"
        OR "business process adaptability"
        OR "process reconfiguration"
        OR "business process reconfiguration"
        OR "process adaptation"
        OR "business process adaptation"
        OR "dynamic process*"
        OR "agile process*"
      )
      AND
      (
        organisation*
        OR organization*
        OR implementation
        OR adoption
        OR readiness
        OR governance
        OR coordination
        OR capability
        OR skill*
        OR competence
        OR culture
        OR structure
        OR leadership
        OR "human technology"
        OR "human-technology"
        OR appropriation
        OR enactment
        OR environment*
        OR institution*
        OR regulation
        OR stakeholder*
        OR "business process management capability"
      )
    )

Purpose: Supplement S1/S2 with explicit evidence about organisational, environmental and relational mechanisms.

Caution: This is expected to be noisy. During the pilot, inspect which terms actually add unique relevant studies before freezing the RQ3 string.

---

# 3. ScienceDirect

## 3.1 Search-interface strategy

ScienceDirect uses a different search system from Scopus. The draft ScienceDirect searches should therefore reproduce the same conceptual logic using its advanced search fields rather than copying Scopus field codes.

For the first pilot, use the main ScienceDirect search or Advanced Search interface, not LeapSpace. If the Advanced Search form is available, use its Title, Abstract or Keywords field. The current interface reports a maximum of 8 Boolean operators for a query. This is a database-interface constraint, not a change to the conceptual SLR architecture.

Where the conceptual S1 string exceeds that limit, implement it as a documented set of logically complete subqueries and merge/deduplicate the returned records. Do **not** split the ERP and process-agility blocks into independent searches and treat their separate outputs as the S1 intersection. Each subquery must retain at least one ERP term group AND one process-agility term group.

ScienceDirect supports Boolean operators, quoted phrases, wildcards and field searching (including Title-Abstr-Key / TAK). The search syntax and precedence should be recorded exactly as executed. Do **not** copy the Scopus-specific `TITLE-ABS-KEY(...)` wrapper into LeapSpace and treat the output as a database search.

## 3.2 ScienceDirect S1 — interface-constrained implementation

The full conceptual S1 logic is:

    (ERP / enterprise-system terms) AND (process-agility terms)

The current ScienceDirect interface allows up to 8 Boolean operators in a query. The original S1 contains more than that limit, so it should **not** be entered as one query. The correct implementation is to split each concept block into two synonym groups and run the four cross-combinations below. Each query preserves the required ERP AND process-agility intersection.

Use the **Title, Abstract or Keywords** search field (or the equivalent Title-Abstr-Key/TAK field if exposed by the interface). If the interface accepts the following Boolean syntax, run each query separately and record its exact result count.

### SD-S1a

    ("enterprise resource planning" OR ERP OR "ERP system" OR "enterprise system")
    AND
    ("business process agility" OR "process agility" OR "business process flexibility" OR "process flexibility" OR "process adaptability")

### SD-S1b

    ("enterprise resource planning" OR ERP OR "ERP system" OR "enterprise system")
    AND
    ("business process adaptability" OR "process reconfiguration" OR "business process reconfiguration" OR "process adaptation" OR "business process adaptation")

### SD-S1c

    ("enterprise information system" OR "cloud ERP" OR "cloud-based ERP" OR "ERP-enabled")
    AND
    ("business process agility" OR "process agility" OR "business process flexibility" OR "process flexibility" OR "process adaptability")

### SD-S1d

    ("enterprise information system" OR "cloud ERP" OR "cloud-based ERP" OR "ERP-enabled")
    AND
    ("business process adaptability" OR "process reconfiguration" OR "business process reconfiguration" OR "process adaptation" OR "business process adaptation")

Each query uses exactly 8 Boolean operators (7 OR + 1 AND), staying within the reported ScienceDirect limit. Together, the four queries reproduce the intended cross-product of the two ERP synonym groups and the two process-agility synonym groups. The four result sets should be exported/recorded and then deduplicated before screening.

**Wildcard decision for this pilot:** remove wildcard truncation from S1 rather than replacing it with additional terms. The current S1 terms are already largely phrase-based, and removing truncation keeps the interface-constrained pilot reproducible. If pilot inspection shows that plural/variant forms are being missed, add specific variants in a later documented revision rather than silently changing the query.

**Important:** do not run the ERP block alone and the process-agility block alone as substitutes for S1. That would not test the logical intersection required by RQ1.

## 3.3 ScienceDirect S2

    (
    "enterprise resource planning"
    OR ERP
    OR "ERP system*"
    OR "enterprise system*"
    OR "enterprise information system*"
    OR "cloud ERP"
    OR "cloud-based ERP"
    OR "ERP-enabled"
    )
    AND
    (
    "business process agility"
    OR "process agility"
    OR "business process flexibility"
    OR "process flexibility"
    OR "process adaptability"
    OR "business process adaptability"
    OR "process reconfiguration"
    OR "business process reconfiguration"
    OR "process adaptation"
    OR "business process adaptation"
    OR "dynamic process*"
    OR "agile process*"
    )
    AND
    (
    "technological capability"
    OR "IT capability"
    OR "digital capability"
    OR integration
    OR interoperability
    OR modularity
    OR extensibility
    OR composability
    OR API
    OR "application programming interface"
    OR "service-oriented architecture"
    OR microservice*
    OR "event-driven"
    OR automation
    OR orchestration
    OR "real-time"
    OR "cloud computing"
    )

## 3.4 ScienceDirect S3 — FaaS/serverless

Primary:

    (
    "enterprise resource planning"
    OR ERP
    OR "ERP system*"
    OR "enterprise system*"
    OR "enterprise information system*"
    OR "cloud ERP"
    OR "cloud-based ERP"
    OR "ERP-enabled"
    )
    AND
    (
    "business process agility"
    OR "process agility"
    OR "business process flexibility"
    OR "process flexibility"
    OR "process adaptability"
    OR "business process adaptability"
    OR "process reconfiguration"
    OR "business process reconfiguration"
    OR "process adaptation"
    OR "business process adaptation"
    OR "dynamic process*"
    OR "agile process*"
    )
    AND
    (
    "function as a service"
    OR FaaS
    OR serverless
    OR "serverless computing"
    OR "cloud function*"
    OR "function-based computing"
    )

Sensitivity variant:

    (
    "enterprise resource planning"
    OR ERP
    OR "ERP system*"
    OR "enterprise system*"
    OR "enterprise application*"
    )
    AND
    (
    "function as a service"
    OR FaaS
    OR serverless
    OR "serverless computing"
    OR "cloud function*"
    OR "function-based computing"
    )
    AND
    (
    workflow*
    OR "business process*"
    OR integration
    OR API
    OR orchestration
    OR automation
    )

## 3.5 ScienceDirect S4 — Agentic AI

Primary:

    (
    "enterprise resource planning"
    OR ERP
    OR "ERP system*"
    OR "enterprise system*"
    OR "enterprise information system*"
    OR "cloud ERP"
    OR "cloud-based ERP"
    OR "ERP-enabled"
    )
    AND
    (
    "business process agility"
    OR "process agility"
    OR "business process flexibility"
    OR "process flexibility"
    OR "process adaptability"
    OR "business process adaptability"
    OR "process reconfiguration"
    OR "business process reconfiguration"
    OR "process adaptation"
    OR "business process adaptation"
    OR "dynamic process*"
    OR "agile process*"
    )
    AND
    (
    "agentic AI"
    OR "agentic artificial intelligence"
    OR "AI agent*"
    OR "artificial intelligence agent*"
    OR "autonomous AI"
    OR "autonomous agent*"
    OR "intelligent agent*"
    OR "AI-driven autonom*"
    OR "goal-directed agent*"
    )

Sensitivity variant:

    (
    "enterprise resource planning"
    OR ERP
    OR "ERP system*"
    OR "enterprise system*"
    OR "enterprise application*"
    )
    AND
    (
    "agentic AI"
    OR "agentic artificial intelligence"
    OR "AI agent*"
    OR "autonomous AI"
    OR "autonomous agent*"
    OR "AI-driven autonom*"
    OR "goal-directed agent*"
    )
    AND
    (
    workflow*
    OR "business process*"
    OR orchestration
    OR automation
    OR "enterprise application*"
    )

## 3.6 ScienceDirect S5 — Mechanisms/context

    (
    "enterprise resource planning"
    OR ERP
    OR "ERP system*"
    OR "enterprise system*"
    OR "enterprise information system*"
    OR "cloud ERP"
    OR "cloud-based ERP"
    OR "ERP-enabled"
    )
    AND
    (
    "business process agility"
    OR "process agility"
    OR "business process flexibility"
    OR "process flexibility"
    OR "process adaptability"
    OR "business process adaptability"
    OR "process reconfiguration"
    OR "business process reconfiguration"
    OR "process adaptation"
    OR "business process adaptation"
    OR "dynamic process*"
    OR "agile process*"
    )
    AND
    (
    organisation*
    OR organization*
    OR implementation
    OR adoption
    OR readiness
    OR governance
    OR coordination
    OR capability
    OR skill*
    OR competence
    OR culture
    OR structure
    OR leadership
    OR "human technology"
    OR "human-technology"
    OR appropriation
    OR enactment
    OR environment*
    OR institution*
    OR regulation
    OR stakeholder*
    OR "business process management capability"
    )

---

# 4. Common filters

## Primary evidence window

2020–2026.

Do not apply additional restrictions during the first vocabulary pilot unless required by the interface. Once the string is validated, apply the agreed date window consistently and record it.

## Publication type

The exact eligible publication types remain to be finalised in the SLR protocol.

Do not automatically exclude conference papers at this stage because computing/AI and IS research may contain relevant conference literature.

## Language

Final language limits remain unresolved and must be stated explicitly in the protocol.

## Subject-area filters

Do not apply aggressive subject-area filters during the initial pilot. The cross-disciplinary nature of ERP + process agility + emerging technology makes premature filtering risky.

---

# 5. Pilot procedure

For each stream and database, record:

| Field | Required record |
|---|---|
| Database | Scopus / ScienceDirect |
| Interface | Exact interface/version if visible |
| Search date | YYYY-MM-DD |
| Stream | S1–S5; for interface-split searches use subquery IDs such as SD-S1a–SD-S1d |
| Search field | e.g. TITLE-ABS-KEY or ScienceDirect Title/Abstract/Keywords |
| Exact query | Copy/paste the actual executed string; record each subquery separately when interface limits require decomposition |
| Date filter | Exact filter used |
| Other filters | Document type, language, subject area, etc. |
| Result count | Exact number returned |
| Known seed studies retrieved | Yes/no + citations |
| Major false positives | Short categories/examples |
| Major false negatives | Known relevant studies missed |
| Search modification | Exact change |
| Reason | Evidence-based rationale |
| Status | Draft / revised / candidate frozen |

---

# 6. Seed-study validation

The first pilot should test whether S1 can retrieve known terminology from the seed set already documented in the search architecture.

At minimum, test:

- Seethamraju & Diatha (2013) — historical terminology seed.
- Jesus & Lima (2021) — ERP + process reconfiguration.
- Syamil et al. (2022) — ERP + business-process outcomes / organisational agility.
- Wang, Xu & She (2022) — cloud information systems + agile BPM.
- Contemporary Agentic Business Process Management material — S4 terminology validation.

Seed retrieval is a validation test, not an automatic inclusion decision.

---

# 7. Search-quality decision rules

A query is not considered successful merely because it returns many records.

The pilot should evaluate:

1. Known-item retrieval — does the search retrieve relevant seed studies?
2. Precision/noise — what proportion of inspected records appear relevant?
3. Vocabulary coverage — are relevant studies using alternative terminology?
4. Unique contribution — does a stream/database identify relevant studies not found elsewhere?
5. Reproducibility — can the same query be rerun and documented?
6. Conceptual fit — does the retrieval remain centred on ERP-enabled process agility?

Do not optimise solely for result volume.

---

# 8. Current status

Draft v0.2 — ScienceDirect is the current formal database; search strings remain subject to pilot validation and supervisor review. Main screening has not started.

After the pilot:

1. record retrieval counts and seed-study checks;
2. revise the concept dictionary only where justified by evidence;
3. freeze the conceptual strings as v1.0;
4. translate the frozen logic into every confirmed database;
5. prepare the formal SLR protocol and search appendix;
6. send the protocol + draft/frozen search strings to Dr. Popovs;
7. begin main screening only after the supervisor review gate.

## 9. Pilot-interface correction

The 2026-09-20 pilot exposed an important interface distinction:

- **Scopus Preview** is not evidence of full Scopus search entitlement.
- **ScienceDirect LeapSpace** is an AI discovery/conversation feature. Its generated synthesis may be useful for terminology and seed discovery, but it does not substitute for a reproducible database query with a recorded result count.
- The two LeapSpace prompts used during the pilot separated the ERP concept block from the process-agility block. The resulting outputs therefore do not establish the intersection of the two blocks and should not be entered as S1 retrieval results.
- The ScienceDirect Advanced Search interface currently reports a maximum of 8 Boolean operators. This requires interface-constrained decomposition of S1 into complete ERP AND process-agility subqueries (SD-S1a–SD-S1d), not independent concept-block searches. The subqueries must be merged and deduplicated before screening.

The LeapSpace outputs may be retained as exploratory discovery notes only. Any references discovered there must be independently verified in the formal database/search workflow before they enter the review corpus.

## 10. Syntax/source notes

Scopus's current Advanced Search documentation supports field codes such as TITLE-ABS-KEY, Boolean operators and proximity operators such as W/n and PRE/n. It also documents wildcard and phrase-search behaviour.

ScienceDirect uses a separate search database from Scopus and primarily provides full-text journal/book content; therefore its searches should be documented independently rather than represented as a duplicate Scopus search. Elsevier's current ScienceDirect search guidance states that Advanced Search supports up to 8 Boolean operators, with grouping via parentheses. This interface constraint is documented here as a database-specific implementation decision, not as a change to the underlying SLR concept blocks.

External syntax references used for this draft:

- Elsevier Scopus Support Center — Advanced Search.
- Elsevier ScienceDirect search guidance.
