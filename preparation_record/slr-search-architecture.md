# SLR Search Architecture v0.2

**Phase:** 2 — Systematic Literature Review Design  
**Status:** Working design for supervisor review; operational source set constrained by verified access  
**Primary evidence window:** 2020–2026

## 1. Purpose

This document defines the architecture for locating literature relevant to RQ1–RQ3 without turning the review into an unrestricted search for ERP, AI, cloud, or agility literature.

The search strategy is deliberately **multi-stream and concept-block based**. A single giant Boolean query is not treated as the default because the three RQs require different kinds of evidence and some constructs—especially organisational mechanisms and emerging Agentic AI terminology—are unlikely to be captured reliably by one fixed query.

PRISMA 2020 requires the final review to report the full search strategy for each database/source, including limits and filters. The final database-specific strings will therefore be recorded separately after the concept blocks are piloted and translated to each interface. The conceptual architecture is retained even where an intended database cannot be operationally searched.

## 2. Search architecture principle

The search should work from the research questions backwards:

**RQ1 — establish the phenomenon**  
ERP/enterprise-system context + process-agility/process-adaptability concepts.

**RQ2 — identify technological capabilities**  
Start from the core phenomenon corpus, then use targeted capability searches for known lenses (FaaS/serverless and Agentic AI) and citation chaining to identify additional capabilities that emerge from the literature.

**RQ3 — explain mechanisms and conditions**  
Use the core phenomenon corpus plus a targeted organisational/context/mechanism stream. Do not require a predetermined theoretical vocabulary such as TOE or AST in the search string.

This creates a layered retrieval strategy rather than forcing every concept into every query.

## 3. Concept blocks

### Block A — ERP / enterprise-system context

**Core candidates:**

- "enterprise resource planning"
- ERP
- "ERP system*"
- "enterprise system*"
- "enterprise information system*"
- "cloud ERP"
- "cloud-based ERP"
- "ERP-enabled"

**Rationale:** The literature relevant to process agility may use ERP terminology or the broader enterprise-systems terminology used in foundational research. The broader terms should be controlled by the process-agility block and eligibility criteria rather than searched independently.

### Block B — process agility / adaptability

**Core candidates:**

- "business process agility"
- "process agility"
- "business process flexibility"
- "process flexibility"
- "process adaptability"
- "business process adaptability"
- "process reconfiguration"
- "business process reconfiguration"
- "process adaptation"
- "business process adaptation"
- "dynamic process*"
- "agile process*"

**Rationale:** The provisional construct is intentionally not locked to one phrase. Existing research uses related language such as business process agility, flexibility, adaptability and reconfiguration. The final synonym set must be tested against known relevant studies before being frozen.

### Block C — technological capability / architecture

This block is **not initially required in the broad RQ1 search**.

**Candidate terms for targeted RQ2 searches:**

- "technological capability"
- "IT capability"
- "digital capability"
- integration
- interoperability
- modularity
- extensibility
- composability
- API
- "application programming interface"
- "service-oriented architecture"
- microservice*
- "event-driven"
- automation
- orchestration
- "real-time"
- "cloud computing"

**Rationale:** Requiring this block in the core search could exclude studies that discuss relevant capabilities without using capability language. Capability terms should therefore be used selectively for targeted searches and as extraction categories.

### Block D — FaaS / serverless

**Targeted candidates:**

- "function as a service"
- FaaS
- serverless
- "serverless computing"
- "cloud function*"
- "function-based computing"

**Optional vendor/platform terms for sensitivity testing, not as primary conceptual terms:**

- "AWS Lambda"
- "Azure Functions"
- "Google Cloud Functions"

**Boundary:** A FaaS/serverless study enters the core corpus only when it has a meaningful ERP, enterprise-process, workflow, integration, or process-adaptability connection.

### Block E — Agentic AI

**Targeted candidates:**

- "agentic AI"
- "agentic artificial intelligence"
- "AI agent*"
- "artificial intelligence agent*"
- "autonomous AI"
- "autonomous agent*"
- "intelligent agent*"
- "AI-driven autonom*"
- "goal-directed agent*"

**Context terms for sensitivity testing:**

- ERP
- "enterprise system*"
- workflow*
- "business process*"
- orchestration
- automation
- "enterprise application*"

**Boundary:** Generic intelligent-agent literature is not automatically relevant. Broad terms such as "intelligent agent*" require strong ERP/process-context constraints because they have substantial historical literature unrelated to contemporary Agentic AI.

### Block F — organisational / environmental / relational mechanisms

**Candidate terms for targeted RQ3 searches:**

- organisation* / organization*
- implementation
- adoption
- readiness
- governance
- coordination
- integration
- capability
- skill*
- competence
- culture
- structure
- leadership
- "human technology"
- "human-technology"
- appropriation
- enactment
- environment*
- institution*
- regulation
- stakeholder*
- "business process management capability"

**Rationale:** These terms are retrieval aids, not predetermined explanatory variables. Their inclusion does not commit the thesis to TOE, AST, dynamic capabilities, socio-technical theory, or any other framework.

## 4. Proposed search streams

### Stream S1 — Core phenomenon search (RQ1)

**Concept structure:**

A (ERP/enterprise systems) AND B (process agility/adaptability)

Purpose:

- identify literature that directly conceptualises or studies ERP/enterprise-system effects on process-level agility;
- establish the vocabulary used by the field;
- identify definitions, dimensions, mechanisms and candidate technological capabilities.

This is the principal discovery stream and should be broad enough to avoid prematurely defining the phenomenon.

### Stream S2 — Capability-focused search (RQ2)

**Concept structure:**

A AND B AND C

Purpose:

- increase retrieval of studies explicitly discussing technological capabilities, architectures or mechanisms;
- supplement—not replace—the S1 corpus.

This stream should be piloted carefully because the capability block can become either too restrictive or too broad.

### Stream S3 — FaaS/serverless targeted search (RQ2)

**Concept structure:**

A AND B AND D

and, if retrieval is sparse:

A AND D AND (workflow* OR "business process*" OR integration OR API OR enterprise)

Purpose:

- test whether FaaS/serverless has a sufficiently developed ERP/process-agility evidence base;
- prevent the emerging technology from disappearing simply because authors use different terminology.

A sparse or highly conceptual result is itself a legitimate finding and must not be compensated for by lowering eligibility standards.

### Stream S4 — Agentic AI targeted search (RQ2)

**Concept structure:**

A AND B AND E

and, where needed:

A AND E AND (workflow* OR "business process*" OR orchestration OR automation)

Purpose:

- capture contemporary Agentic AI/AI-agent research connected to ERP and enterprise processes;
- distinguish emerging Agentic AI terminology from the much older intelligent-agent literature.

Because the terminology is still evolving, citation chaining from eligible seed studies will be important.

### Stream S5 — Mechanism/context search (RQ3)

**Concept structure:**

A AND B AND F

Purpose:

- identify studies that explicitly connect ERP/process agility with organisational, environmental or relational conditions;
- supplement mechanism evidence that may not be visible in the title/abstract of S1 studies.

Theoretical labels are not mandatory search terms. Theory selection remains a later synthesis decision.

### Stream S6 — Citation chaining / supplementary discovery

Applied to:

- highly relevant eligible studies;
- systematic/narrative reviews identified during searching;
- seminal pre-2020 studies used for conceptual grounding;
- studies that introduce important capability terminology;
- FaaS and Agentic AI seed studies.

Methods:

- backward citation searching;
- forward citation searching;
- related-record functions where available;
- author/keyword chaining only where justified.

Citation-chaining records must still pass the same eligibility criteria. They are not automatically included.

## 5. Why multiple streams are preferable to one giant query

The central risk is **conceptual overconstraint**.

For example, a single query requiring:

ERP AND process agility AND technological capability AND organisational conditions AND FaaS AND Agentic AI

would retrieve only studies using all of those concepts simultaneously. That would be inappropriate because:

- RQ1 does not require FaaS or Agentic AI;
- RQ2 asks which capabilities are relevant, so the relevant capability set cannot be assumed in advance;
- RQ3 asks how conditions and mechanisms connect capabilities to realised agility, so not every relevant study will use the same organisational vocabulary;
- FaaS and Agentic AI are lenses rather than eligibility requirements for the whole thesis.

The multi-stream design preserves breadth while allowing focused sensitivity searches.

## 6. Operational source strategy

The intended multi-database design was constrained by verified institutional access during the access-validation period.

### Formal database retrieval

- **ScienceDirect:** accessible and used for formal operational searching.
- **Scopus:** institutional/full access not verified; Scopus Preview is not treated as a formal Scopus search.
- **EBSCO:** not operationally available because TSI Library confirmed that remote access requires National Library of Latvia registration, which the researcher cannot currently complete remotely.

### Supplementary sources

- **Academic Complete:** accessible; used as a supplementary scholarly/full-text source rather than treated as a multidisciplinary citation index.
- **Citation chaining and scholarly discovery:** used to identify and verify candidate studies, with every candidate subject to the same eligibility criteria.

These constraints affect coverage, not the research questions or conceptual search architecture. They must be reported explicitly in the final methodology.

## 7. Initial database-translation principle

The conceptual blocks will be translated into database-specific syntax after the database set is confirmed.

Expected field strategy:

- title;
- abstract;
- author keywords;
- indexed subject terms where the database provides them.

The final protocol must preserve the exact string actually run in each database, rather than reporting only a generic master query.

## 8. Search-pilot and validation procedure

Before supervisor submission of the final draft search strings:

1. Select a small set of **known relevant seed studies** from the literature already identified.
2. Run S1 without the final date filter to test conceptual retrieval.
3. Confirm that the core strategy retrieves relevant ERP/process-agility studies.
4. Test S3 and S4 against known FaaS/serverless and Agentic AI enterprise-process material.
5. Inspect false positives and false negatives.
6. Add, remove or modify synonyms only when there is an evidence-based reason.
7. Record every change in the search log.
8. Freeze v1.0 strings after the pilot.
9. Translate the frozen conceptual logic into each database's syntax.
10. Record database, interface, date searched, fields, limits, exact string and result count.

PRISMA 2020 specifically recommends reporting full search strategies and describing how search terms were developed and validated.

## 9. Seed-study validation set

The following sources are useful for terminology and search-pilot validation. They are not automatically part of the final evidence corpus:

- Seethamraju & Diatha (2013), *Influence of ERP systems on business process agility* — useful for the historical ERP + business process agility terminology.
- Jesus & Lima (2021), *Business processes reconfiguration through the implementation of an Enterprise Resource Planning system* — useful for ERP + process reconfiguration terminology.
- Syamil et al. (2022), *The Positive Impact of ERP Usage on Business Process Outcomes and Organizational Agility* — useful for distinguishing process-level outcomes from broader organisational agility.
- Wang, Xu & She (2022), *Effect of cloud-based information systems on the agile development of industrial business process management* — useful for cloud/process-agility terminology.
- The 2026 *Agentic Business Process Management* research manifesto — useful for contemporary agentic-process terminology, while remaining subject to the final eligibility rules.

The pre-2020 Seethamraju study is a terminology/validation seed and does not override the 2020–2026 primary evidence window.

## 10. Search decision rules

- Do not add terms merely because they produce more results.
- Do not remove a term merely because it produces a large result set; first inspect relevance and false positives.
- Do not make FaaS or Agentic AI mandatory in the core search.
- Do not make TOE/AST or another theory mandatory in the search.
- Do not silently change the date window to increase retrieval.
- Do not treat vendor terminology as equivalent to an academic construct without checking the underlying study.
- Record all material search-string changes.
- Treat citation chaining as a supplementary retrieval method, not as an excuse to abandon systematic database searching.
- A technology is relevant because the included evidence connects it to ERP-enabled process agility, not because it is fashionable or technically novel.

## 11. Current status

**Architecture status: Working v0.2.**

The conceptual search architecture is retained. The operational formal database set is currently limited to ScienceDirect because institutional Scopus access could not be verified and EBSCO access is not currently available.

The next protocol tasks are:

1. complete the ScienceDirect S1–S5 pilot;
2. inspect retrieval quality and seed-study coverage;
3. freeze the accessible database strings;
4. finalise eligibility, screening and quality-appraisal rules;
5. maintain the documented Scopus/EBSCO access limitation;
6. send the SLR protocol and database-specific search strings to Dr. Popovs before main screening.
