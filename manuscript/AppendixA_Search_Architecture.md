# APPENDIX A: SEARCH ARCHITECTURE, QUERIES AND RETRIEVAL LOG

## A.1 Database and access

| Item | Value |
|---|---|
| Formal database | ScienceDirect |
| Supplementary source available | Academic Complete (not used to extend the record set) |
| Scopus | Institutional access not verified; not used |
| EBSCO | Unavailable; not used |
| Field searched | Title, Abstract or Keywords |
| Evidence window | 2020–2026 |
| Retrieval dates | 25–28 November 2026 |
| Export format | RIS, one file per results page |

ScienceDirect's interface reports a limit of 8 Boolean operators per query. The conceptual stream strings were therefore implemented as logically complete sub-queries, each retaining at least one enterprise-system term group AND one process-agility term group, and the returned sets were merged and deduplicated. No stream was implemented by running its two blocks independently.

## A.2 Stream structure

| Stream | Research question | Concept |
|---|---|---|
| S1 | RQ1 | Core phenomenon: ERP / enterprise systems and process agility, flexibility, adaptability, reconfiguration |
| S2 | RQ2 | Technological capability: integration, interoperability, automation, orchestration |
| S3 | RQ2 | Cloud computing, function-as-a-service and serverless process platforms |
| S4 | RQ2 | Agentic AI, autonomous agents and AI-enabled workflows |
| S5 | RQ3 | Organisational, environmental and relational mechanisms: implementation, readiness, governance, coordination, competence, institution, regulation |
| S6 | Supplementary | Citation chaining (not executed as a systematic route; recorded as unused) |

## A.3 Queries and per-query retrieval

Fourteen queries were executed, producing eighteen export files. Counts are raw records before deduplication.

**Table A.1. Queries, streams and raw retrieval**

| Query | Stream | Raw records | Result-set files |
|---|---|---:|---:|
| SD-S1a ERP × process agility | S1 | 247 | 3 |
| SD-S1b ERP × process reconfiguration | S1 | 111 | 2 |
| SD-S1c Enterprise systems × process agility | S1 | 44 | 1 |
| SD-S1d Enterprise systems × process adaptation | S1 | 20 | 1 |
| SD-S2a Technological capabilities | S2 | 52 | 1 |
| SD-S2b Integration and interoperability | S2 | 56 | 1 |
| SD-S2c Automation and orchestration | S2 | 44 | 1 |
| SD-S3a FaaS / serverless and agility | S3 | 1 | 1 |
| SD-S3c Serverless workflows | S3 | 50 | 1 |
| SD-S4c Agentic AI workflows | S4 | 131 | 2 |
| SD-S5a Implementation and adoption | S5 | 55 | 1 |
| SD-S5b Readiness and governance | S5 | 38 | 1 |
| SD-S5c Coordination and competence | S5 | 43 | 1 |
| SD-S5d Institution and regulation | S5 | 36 | 1 |
| **Total** | | **928** | **18** |

**Table A.2. Stream-level reconciliation**

| Stream | Raw | Unique after dedup | Included at title/abstract | Appraised at full text |
|---|---:|---:|---:|---:|
| S1 | 422 | 372 | 27 | 9 |
| S2 | 152 | 56 | 7 | 3 |
| S3 | 51 | 50 | 2 | 0 |
| S4 | 131 | 131 | 15 | 9 |
| S5 | 172 | 57 | 7 | 3 |
| **Total** | **928** | **540 unique (13 records in more than one stream)** | **46** | **18** |

## A.4 Query strings as executed: S1

Each S1 sub-query joins one enterprise-system block to one phenomenon block with AND. They are shown below as blocks; the conjunction applies across the row.

**Table A.3. S1 sub-queries**

| Query | Enterprise-system block | Phenomenon block (joined by AND) |
|---|---|---|
| SD-S1a | "enterprise resource planning" OR ERP OR "ERP system" OR "enterprise system" | "business process agility" OR "process agility" OR "business process flexibility" OR "process flexibility" OR "process adaptability" |
| SD-S1b | "enterprise resource planning" OR ERP OR "ERP system" OR "enterprise system" | "business process adaptability" OR "process reconfiguration" OR "business process reconfiguration" OR "process adaptation" OR "business process adaptation" |
| SD-S1c | "enterprise information system" OR "cloud ERP" OR "cloud-based ERP" OR "ERP-enabled" | "business process agility" OR "process agility" OR "business process flexibility" OR "process flexibility" OR "process adaptability" |
| SD-S1d | "enterprise information system" OR "cloud ERP" OR "cloud-based ERP" OR "ERP-enabled" | "business process adaptability" OR "process reconfiguration" OR "business process reconfiguration" OR "process adaptation" OR "business process adaptation" |

Each sub-query uses exactly eight Boolean operators (seven OR plus one AND), which is the interface maximum. Wildcard truncation was removed from the S1 pilot so that the queries remain reproducible within that limit; plural and variant forms were therefore not systematically captured, which is a limitation of the executed search rather than of the design.

## A.5 Query strings as specified for S2 to S5

The protocol specifies three-block conjunctive strings for S2 to S5. The interface limit rules out entering them as written, so each was implemented as a set of logically complete sub-queries retaining the same conjunction, and the returned sets were merged. The specified blocks are reproduced below; the as-executed sub-query variants are preserved in the export archive and can be supplied on request.

**Table A.4. S2 to S5 query blocks**

| Query | Block 1: enterprise system | Block 2: phenomenon | Block 3: added concept |
|---|---|---|---|
| SD-S2 technological capability | "enterprise resource planning" OR ERP OR "ERP system" OR "enterprise system" OR "enterprise information system" OR "cloud ERP" OR "cloud-based ERP" OR "ERP-enabled" | process agility, flexibility, adaptability, reconfiguration and adaptation phrases (as S1a and S1b combined) | "technological capability" OR "IT capability" OR "digital capability" OR integration OR interoperability OR modularity OR extensibility OR composability OR API OR "application programming interface" OR "service-oriented architecture" OR microservice OR "event-driven" OR automation OR orchestration OR "real-time" OR "cloud computing" |
| SD-S3 FaaS and serverless, primary | as S1 | as S1 | "function as a service" OR FaaS OR serverless OR "serverless computing" OR "cloud function" OR "function-based computing" |
| SD-S3 FaaS and serverless, sensitivity variant | "enterprise resource planning" OR ERP OR "ERP system" OR "enterprise system" OR "enterprise application" | "function as a service" OR FaaS OR serverless OR "serverless computing" OR "cloud function" OR "function-based computing" | workflow OR "business process" OR integration OR API OR orchestration OR automation |
| SD-S4 agentic AI, primary | as S1 | as S1 | "agentic AI" OR "agentic artificial intelligence" OR "AI agent" OR "artificial intelligence agent" OR "autonomous AI" OR "autonomous agent" OR "intelligent agent" OR "AI-driven autonomous" OR "goal-directed agent" |
| SD-S4 agentic AI, sensitivity variant | "enterprise resource planning" OR ERP OR "ERP system" OR "enterprise system" OR "enterprise application" | "agentic AI" OR "agentic artificial intelligence" OR "AI agent" OR "autonomous AI" OR "autonomous agent" OR "AI-driven autonomous" OR "goal-directed agent" | workflow OR "business process" OR orchestration OR automation OR "enterprise application" |
| SD-S5 mechanisms and context | as S1 | as S1 | organisation OR organization OR implementation OR adoption OR readiness OR governance OR coordination OR capability OR skill OR competence OR culture OR structure OR leadership OR "human technology" OR "human-technology" OR appropriation OR enactment OR environment OR institution OR regulation OR stakeholder OR "business process management capability" |

Where a row reads "as S1", the block is the eight-term enterprise-system block and the twelve-term process-agility block of the S1 specification, used unchanged.

### Note on the executed queries

The per-query record names in Table A.1, for example SD-S5a implementation and adoption and SD-S5b readiness and governance, reflect the sub-query division actually used. Splitting a three-block conjunction into sub-queries that each retain all three blocks cannot broaden a result set; the behaviour reported in Section A.6 therefore indicates that the interface applied the blocks disjunctively in practice. The specification above is reported as the design, and the behaviour is reported as an execution defect.

## A.6 Retrieval behaviour observed

Two properties of the retrieved corpus are reported as findings about the search, not about the literature.

**Boolean expansion.** The documented strings require both blocks to be present. In the returned corpus, 38 of the 540 unique records (7.0 per cent) contain an ERP term. The proportion is stable across all fourteen queries, ranging from 4.9 to 7.6 per cent. A uniform rate of that kind indicates that the interface matched terms disjunctively across the query rather than requiring the two blocks to intersect, so that records matching only a generic phenomenon term were returned alongside records matching both blocks. The effect was verified by full-text and abstract term counts on the retrieved set, and it accounts for the majority of the 377 T1 exclusions.

**Stream redundancy.** All 56 unique records from S2 also appear in S1, and all 57 unique records from S5 appear in S1 or S2. Because both streams add a conjunct to the S1 concept, a subset relationship is expected; the practical consequence is that S2 and S5 did not extend coverage, and the review does not claim five independent bodies of evidence.

These observations were used to interpret the evidence base. They did not permit retrospective correction of retrieval, and a corrected search is the first item on the research agenda in Chapter Five.

## A.7 Provenance of the document archive

The document archive contains 377 unique PDFs assembled from four upload routes. Deduplication was by SHA-256 hash, not by filename, because 120 files in the archive share only 76 distinct filenames. Files were matched to records by title verification at the document level. Automated token-coverage matching initially proposed 339 links; inspection showed that title tokens frequently occur in the reference lists of unrelated papers, and the count was rejected. Only links confirmed at title level were accepted, producing 21 verified full texts corresponding to included records.

The archive, the RIS exports and the matching record are retained in the supplementary materials and are not reproduced here. The screening register in Appendix B carries, for each record, the stream membership, the decision, the reason code and the full-text status.

---

**Data availability.** The ScienceDirect export files, the screening register, the appraisal and extraction records and the scripts that recompute the counts are provided in the supplementary materials submitted with the thesis (a shared repository, `Phil237/erp-agentic-ai-thesis-public`, and an archive of the same files).
