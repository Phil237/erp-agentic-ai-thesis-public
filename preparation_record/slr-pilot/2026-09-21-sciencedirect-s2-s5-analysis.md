# ScienceDirect S2–S5 Pilot Analysis — 2026-09-21

**Status:** Pilot analysis complete; operational search strategy prepared for supervisor review  
**Database:** ScienceDirect  
**Primary evidence window:** 2020–2026  
**Formal role:** ScienceDirect is the currently verified formal database search source  
**Main screening:** NOT started

## 1. Purpose

This note records the interpretation of the completed S2–S5 ScienceDirect pilot. The pilot tests retrieval behaviour for the three RQ2/RQ3 capability and mechanism streams without treating result volume as evidence of relevance.

The pilot was executed in the ScienceDirect search interface with the 2020–2026 year filter. The interface did not support wildcard syntax in the executed searches, so wildcard-bearing conceptual terms were tested without wildcards. The exact executed forms are preserved in the operational search log.

## 2. Pilot result counts

| Stream | Pilot query | 2020–2026 results | Interpretation |
|---|---|---:|---|
| S2a | ERP + process agility + technological/IT capability | 50 | Viable targeted capability retrieval |
| S2b | ERP + process agility + integration/interoperability | 54 | Viable targeted capability retrieval |
| S2c | ERP + process agility + automation/orchestration | 42 | Viable targeted capability retrieval |
| S3a | ERP + process agility + FaaS/serverless | 1 | Very sparse direct intersection |
| S3b | ERP + process agility + serverless/cloud-function terminology | 0 | No direct retrieval in this pilot |
| S3c | ERP + workflow/business process + FaaS/serverless | 47 | Useful sensitivity/discovery route |
| S4a | ERP + process agility + agentic AI terminology | 0 | No direct retrieval in this pilot |
| S4b | ERP + process agility + AI-agent/autonomous-AI terminology | 0 | No direct retrieval in this pilot |
| S4c | ERP + workflow/business process + agentic AI/AI-agent terminology | 111 | Broad but potentially important sensitivity route |
| S5a | ERP + process agility + implementation/adoption | 53 | Viable mechanism/context retrieval |
| S5b | ERP + process agility + readiness/governance | 36 | Viable mechanism/context retrieval |
| S5c | ERP + process agility + coordination/competence | 41 | Viable mechanism/context retrieval |
| S5d | ERP + process agility + institution/regulation | 34 | Viable mechanism/context retrieval |

The S5b count was accepted only after the year filter was corrected to 2020–2026.

## 3. Interpretation

### 3.1 S2 — Technological capabilities

All three representative capability categories retrieve a substantial but manageable number of records (42–54).

This supports retaining S2 as a supplementary targeted stream rather than replacing S1. The pilot does not justify executing a large cross-product of every capability synonym. Instead, the categories can be used to discover capability vocabulary and identify relevant records for citation chaining.

The result counts alone do not establish precision. The visible records include both directly ERP-relevant work and broader IT-capability/agility literature, so eligibility screening remains essential.

### 3.2 S3 — FaaS/serverless

The direct intersection is sparse:

- S3a = 1
- S3b = 0

Relaxing the explicit process-agility vocabulary while retaining ERP + workflow/business-process context produces S3c = 47.

This pattern suggests that FaaS/serverless terminology may occur in enterprise workflow/process studies without authors explicitly using the phrase “process agility”.

Methodological implication: retain S3c as a **sensitivity/discovery route**, not as a relaxed inclusion rule. A record retrieved through S3c must independently demonstrate a meaningful connection to ERP-enabled process agility to enter the core corpus.

The pilot does not justify adding vendor terms or broadening the FaaS stream solely to increase retrieval.

### 3.3 S4 — Agentic AI

The direct intersections are empty:

- S4a = 0
- S4b = 0

The sensitivity route produces S4c = 111.

The visible first results include contemporary Agentic AI/ERP material, including a 2025 paper titled “A Model for Integrating Artificial Intelligence with ERP Systems – Towards Autonomous Business Management Systems”. This demonstrates that the zero direct counts should not be interpreted as evidence that no relevant literature exists.

Methodological implication: S4c should remain a targeted sensitivity/discovery route. Historical “AI agent” or “intelligent agent” records must not be treated as Agentic AI evidence merely because the search retrieves them; eligibility requires contemporary agentic/autonomous enterprise-process relevance and connection to the review phenomenon.

Because S4c is substantially broader than S4a/S4b, the screening rules must carry the burden of relevance rather than further broadening the query.

### 3.4 S5 — Organisational/environmental/relational mechanisms

All four representative categories retrieve meaningful results:

- implementation/adoption = 53
- readiness/governance = 36
- coordination/competence = 41
- institution/regulation = 34

This supports retaining S5 as a targeted supplementary mechanism stream.

The pilot does not justify expanding immediately to every term in the mechanism dictionary. Additional terms may be captured during citation chaining and extraction from S1/S2/S3/S4 studies.

## 4. Cross-stream conclusion

The pilot supports the existing multi-stream architecture:

1. S1 remains the principal phenomenon search.
2. S2 remains a targeted capability search.
3. S3c should be retained as the FaaS/serverless sensitivity route.
4. S4c should be retained as the Agentic AI sensitivity route.
5. S5 remains a targeted mechanism/context stream.
6. S6 citation chaining remains necessary as a documented supplementary retrieval route.

The pilot does not justify making FaaS or Agentic AI mandatory in the core search, expanding searches merely to increase result counts, changing the 2020–2026 evidence window, or beginning screening before supervisor review.

## 5. Search-implementation constraint

ScienceDirect did not accept wildcard syntax in the executed interface searches used for this pilot. Terms such as workflow*, business process*, AI agent*, cloud function* and institution* were therefore executed without wildcards.

This is an implementation constraint, not a conceptual change to the search architecture. The final search log must preserve the exact syntax actually executed.

## 6. Validation status

The pilot demonstrates that S2–S5 are operationally searchable and produces differentiated retrieval patterns.

However, this pilot should not be represented as a full precision/recall validation. The supplied screenshots document result counts and selected visible records, but they do not constitute a complete relevance audit of every result or a full known-item validation for every stream.

The main purpose of the pilot is therefore search-strategy calibration and documentation, not premature screening.

## 7. Supervisor-review recommendation

The evidence supports submitting the protocol and the operational ScienceDirect search strategy for supervisor review with the following status:

- conceptual search architecture: retained;
- operational ScienceDirect source: retained;
- S1: interface-constrained four-subquery implementation retained;
- S2: three representative targeted searches retained;
- S3: direct searches retained as pilot evidence; S3c retained as sensitivity route;
- S4: direct searches retained as pilot evidence; S4c retained as sensitivity route;
- S5: four representative mechanism categories retained;
- S6: citation chaining retained;
- main screening: blocked pending supervisor review.
