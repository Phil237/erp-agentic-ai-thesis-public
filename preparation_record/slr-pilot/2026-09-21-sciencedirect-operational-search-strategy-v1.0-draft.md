# ScienceDirect Operational Search Strategy — Draft v1.0 for Supervisor Review

**Database:** ScienceDirect  
**Evidence window:** 2020–2026  
**Interface:** ScienceDirect search / Advanced Search  
**Status:** Draft for supervisor review; not frozen for main screening  
**Main screening:** NOT started

## 1. Operational principle

The conceptual search architecture is defined in 00_project/slr-search-architecture.md. Because the ScienceDirect interface constrains Boolean-query construction and did not support wildcard syntax in the pilot interface, the operational searches use a compact set of representative terms and sensitivity routes.

The exact executed syntax below is the audit record for the completed S2–S5 pilot. It should not be silently substituted with the broader conceptual dictionary.

All searches used the 2020–2026 year filter.

## 2. S2 — Technological capability / RQ2

### SD-S2a
("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND ("technological capability" OR "IT capability")

**Result count:** 50

### SD-S2b
("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (integration OR interoperability)

**Result count:** 54

### SD-S2c
("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (automation OR orchestration)

**Result count:** 42

**Pilot decision:** Retain S2a–S2c as representative targeted capability searches. Do not expand to the full capability dictionary before supervisor review.

## 3. S3 — FaaS/serverless / RQ2

### SD-S3a
("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND ("function as a service" OR serverless)

**Result count:** 1

### SD-S3b
("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND ("serverless computing" OR "cloud function")

**Result count:** 0

### SD-S3c — sensitivity route
("enterprise resource planning" OR ERP) AND (workflow OR "business process") AND ("function as a service" OR serverless)

**Result count:** 47

**Pilot decision:** Retain S3a/S3b as documented direct-intersection tests and S3c as the operational sensitivity/discovery route. Records from S3c must still demonstrate a meaningful connection to ERP-enabled process agility to enter the core corpus.

## 4. S4 — Agentic AI / RQ2

### SD-S4a
("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND ("agentic AI" OR "agentic artificial intelligence")

**Result count:** 0

### SD-S4b
("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND ("AI agent" OR "autonomous AI")

**Result count:** 0

### SD-S4c — sensitivity route
("enterprise resource planning" OR ERP) AND (workflow OR "business process") AND ("agentic AI" OR "AI agent")

**Result count:** 111

**Pilot decision:** Retain S4a/S4b as documented direct-intersection tests and S4c as the operational sensitivity/discovery route. Search retrieval alone does not establish that an “AI agent” record concerns contemporary Agentic AI or ERP-enabled process agility.

## 5. S5 — Mechanisms/context / RQ3

### SD-S5a
("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (implementation OR adoption)

**Result count:** 53

### SD-S5b
("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (readiness OR governance)

**Result count:** 36

### SD-S5c
("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (coordination OR competence)

**Result count:** 41

### SD-S5d
("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (institution OR regulation)

**Result count:** 34

**Pilot decision:** Retain S5a–S5d as representative mechanism/context categories. Do not expand the full mechanism dictionary before supervisor review.

## 6. Wildcard limitation

The ScienceDirect interface used for the pilot did not accept wildcard syntax. The following conceptual forms were therefore executed without wildcards:

- workflow* → workflow
- business process* → business process
- AI agent* → AI agent
- cloud function* → cloud function
- institution* → institution

This limitation must be reported in the search log and final methodology. The conceptual search dictionary remains broader than the executed pilot strings.

## 7. Relation to S1

S1 remains the core phenomenon stream and is documented separately because its full conceptual blocks required four interface-constrained cross-combination searches.

The S2–S5 searches are supplementary targeted streams. They should not be added together as though they represent mutually exclusive populations; substantial overlap is expected.

## 8. Supervisor gate

This operational strategy is prepared for supervisor review. It does not authorise main screening.

After supervisor feedback, the final search log should record for each executed search:

- exact date;
- interface;
- field selection;
- exact syntax;
- filters;
- result count;
- export/retrieval record;
- deduplication status;
- any post-review modifications.
