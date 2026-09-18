# SLR Search Concept Dictionary v0.1

**Phase:** 2 — Systematic Literature Review Design  
**Status:** Working dictionary for search-pilot use

## Purpose

This dictionary records candidate search vocabulary before database-specific Boolean strings are frozen. Terms are organised by conceptual block so that additions and removals can be justified and traced.

| Block | Core / candidate term | Role | Notes |
|---|---|---|---|
| ERP | "enterprise resource planning" | Core | Full phrase |
| ERP | ERP | Core | Acronym; potential false positives must be monitored |
| ERP | "ERP system*" | Core | Database truncation syntax may vary |
| ERP | "enterprise system*" | Candidate | Broader historical IS terminology |
| ERP | "enterprise information system*" | Candidate | Use only with process-agility constraints |
| ERP | "cloud ERP" | Candidate | Explicit contemporary ERP form |
| ERP | "cloud-based ERP" | Candidate | Variant |
| ERP | "ERP-enabled" | Candidate | May improve process-context retrieval |
| Agility | "business process agility" | Core | Most direct phrase |
| Agility | "process agility" | Core | Direct phrase |
| Agility | "business process flexibility" | Core | Related construct |
| Agility | "process flexibility" | Core | Related construct |
| Agility | "process adaptability" | Core | Related construct |
| Agility | "business process adaptability" | Core | Related construct |
| Agility | "process reconfiguration" | Candidate | Important process-level outcome |
| Agility | "business process reconfiguration" | Candidate | More specific form |
| Agility | "process adaptation" | Candidate | Potentially broad |
| Agility | "business process adaptation" | Candidate | More specific |
| Agility | "dynamic process*" | Candidate | Broad; pilot required |
| Agility | "agile process*" | Candidate | Broad; pilot required |
| Capability | "technological capability" | Targeted | RQ2 support |
| Capability | "IT capability" | Targeted | RQ2/RQ3 support |
| Capability | "digital capability" | Targeted | Broad; pilot required |
| Architecture | integration | Targeted | Candidate capability; high false-positive risk |
| Architecture | interoperability | Targeted | Candidate capability |
| Architecture | modularity | Targeted | Candidate capability |
| Architecture | extensibility | Targeted | Candidate capability |
| Architecture | composability | Targeted | Candidate capability |
| Architecture | API / "application programming interface" | Targeted | Candidate integration mechanism |
| Architecture | microservice* | Targeted | Candidate architectural capability |
| Architecture | "event-driven" | Targeted | Candidate architectural capability |
| Architecture | automation | Targeted | Broad; use with ERP/process constraints |
| Architecture | orchestration | Targeted | Candidate process mechanism |
| FaaS | "function as a service" | Targeted | Primary conceptual phrase |
| FaaS | FaaS | Targeted | Acronym |
| FaaS | serverless | Targeted | Contemporary terminology |
| FaaS | "serverless computing" | Targeted | Specific form |
| FaaS | "cloud function*" | Targeted | Platform terminology |
| FaaS | "function-based computing" | Candidate | Validate retrieval |
| Agentic AI | "agentic AI" | Targeted | Contemporary term |
| Agentic AI | "agentic artificial intelligence" | Targeted | Variant |
| Agentic AI | "AI agent*" | Targeted | Contemporary/general term |
| Agentic AI | "artificial intelligence agent*" | Targeted | Variant |
| Agentic AI | "autonomous AI" | Targeted | Variant |
| Agentic AI | "autonomous agent*" | Targeted | Requires enterprise/process context |
| Agentic AI | "intelligent agent*" | Candidate | Very broad historical literature; do not use without strong context |
| Agentic AI | "goal-directed agent*" | Candidate | Validate |
| Mechanism | organisation* / organization* | Targeted | Spelling variants |
| Mechanism | implementation | Targeted | Broad |
| Mechanism | adoption | Targeted | Broad |
| Mechanism | readiness | Targeted | Broad |
| Mechanism | governance | Targeted | Potential RQ3 mechanism |
| Mechanism | coordination | Targeted | Relational mechanism |
| Mechanism | skill* / competence | Targeted | Human/organisational condition |
| Mechanism | culture | Targeted | Organisational condition |
| Mechanism | structure | Targeted | Organisational condition |
| Mechanism | leadership | Targeted | Organisational condition |
| Mechanism | appropriation | Candidate | Human–technology relationship |
| Mechanism | enactment | Candidate | Human–technology relationship |
| Mechanism | environment* | Targeted | Environmental condition; broad |
| Mechanism | institution* | Targeted | Environmental condition |
| Mechanism | regulation | Targeted | Environmental condition |
| Mechanism | stakeholder* | Targeted | Relational condition |
| Mechanism | "business process management capability" | Targeted | Candidate mechanism from prior literature |

## Handling rules

1. A candidate term is not automatically included in the frozen string.
2. Terms are promoted to the final search only when pilot evidence shows that they improve relevant retrieval without creating unacceptable noise.
3. Very broad terms such as integration, automation, organization*, and "intelligent agent*" must not be allowed to dominate the core search.
4. Database-specific wildcard and phrase syntax must be recorded separately.
5. Vendor/product terms are supplementary sensitivity terms, not conceptual substitutes.
6. The final dictionary must record rejected terms and the reason for rejection.

## Search-pilot questions

For each block, record:

- Does the term retrieve known relevant studies?
- What major false-positive categories does it introduce?
- Does a synonym identify studies using a different disciplinary vocabulary?
- Does removing the synonym cause known relevant studies to disappear?
- Is the term better suited to database searching, citation chaining, or full-text coding?

## Version control

Changes to this dictionary should be recorded in the decision log once they materially change the search architecture.
