# APPENDIX A: SEARCH ARCHITECTURE, QUERIES AND RETRIEVAL LOG

## A.1 Database and access

| Item | Value |
|---|---|
| Formal database | ScienceDirect (Elsevier) |
| Supplementary source available | Academic Complete (not used to extend the record set) |
| Scopus | Institutional access not verified; not used |
| EBSCO | Unavailable; not used |
| Interface | Advanced Search form |
| Field specified in the protocol | Title, abstract or keywords |
| Box used on the retrieval dates | Not recorded at the time; see Section A.6 |
| Evidence window | 2020 to 2026, applied as the year filter |
| Retrieval dates | 25 to 28 November 2026 (pilot of the strings on 21 September 2026) |
| Export format | RIS, up to 100 records per file |
| Full detail per query | Master evidence workbook (Appendix B), sheet Query_Log |

The interface allows at most eight Boolean operators per search field. S1 uses eight in each of its four sub-queries. S2 to S5 use five. Wildcards were not accepted by the interface in the pilot, so none were used, and plural and variant forms were therefore not systematically captured. This is a limitation of the executed search.

## A.2 Stream structure

| Stream | Research question | Concept added to the enterprise-system block and the phenomenon block |
|---|---|---|
| S1 | RQ1 | Core phenomenon: ERP and enterprise-system terms with process agility, flexibility, adaptability, reconfiguration and adaptation terms |
| S2 | RQ2 | Technological or IT capability; integration or interoperability; automation or orchestration |
| S3 | RQ2 | Function as a service or serverless; sensitivity route with workflow or business process in place of the agility block |
| S4 | RQ2 | Agentic AI or AI agent; sensitivity route with workflow or business process in place of the agility block |
| S5 | RQ3 | Implementation or adoption; readiness or governance; coordination or competence; institution or regulation |

Citation chaining was planned as a supplementary route. It was not carried out, and no record entered the review from any source other than the 14 queries.

## A.3 Queries as executed

Fourteen queries were run and exported as eighteen files. Each string below is the string entered, with its grouping brackets. Counts are raw records before deduplication.

**S1a.** ERP block 1 with agility block 1; the core pairing. Operators: 8. Pilot count (21 September): 245. Export count (November): 247, in 3 files.

    ("enterprise resource planning" OR ERP OR "ERP system" OR "enterprise system") AND ("business process agility" OR "process agility" OR "business process flexibility" OR "process flexibility" OR "process adaptability")

**S1b.** ERP block 1 with agility block 2 (reconfiguration, adaptation). Operators: 8. Pilot count (21 September): 99. Export count (November): 111, in 2 files.

    ("enterprise resource planning" OR ERP OR "ERP system" OR "enterprise system") AND ("business process adaptability" OR "process reconfiguration" OR "business process reconfiguration" OR "process adaptation" OR "business process adaptation")

**S1c.** ERP block 2 (enterprise information system, cloud ERP) with agility block 1. Operators: 8. Pilot count (21 September): 44. Export count (November): 44, in 1 file.

    ("enterprise information system" OR "cloud ERP" OR "cloud-based ERP" OR "ERP-enabled") AND ("business process agility" OR "process agility" OR "business process flexibility" OR "process flexibility" OR "process adaptability")

**S1d.** ERP block 2 with agility block 2; smallest set. Operators: 8. Pilot count (21 September): 19. Export count (November): 20, in 1 file.

    ("enterprise information system" OR "cloud ERP" OR "cloud-based ERP" OR "ERP-enabled") AND ("business process adaptability" OR "process reconfiguration" OR "business process reconfiguration" OR "process adaptation" OR "business process adaptation")

**S2a.** Adds technological or IT capability (RQ2). Operators: 5. Pilot count (21 September): 50. Export count (November): 52, in 1 file.

    ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND ("technological capability" OR "IT capability")

**S2b.** Adds integration or interoperability (RQ2). Operators: 5. Pilot count (21 September): 54. Export count (November): 56, in 1 file.

    ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (integration OR interoperability)

**S2c.** Adds automation or orchestration (RQ2). Operators: 5. Pilot count (21 September): 42. Export count (November): 44, in 1 file.

    ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (automation OR orchestration)

**S3a.** Adds function as a service or serverless (RQ2). Operators: 5. Pilot count (21 September): 1. Export count (November): 1, in 1 file.

    ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND ("function as a service" OR serverless)

**S3c.** Sensitivity route: agility block relaxed to workflow or business process, because S3a returned one record. Operators: 5. Pilot count (21 September): 47. Export count (November): 50, in 1 file.

    ("enterprise resource planning" OR ERP) AND (workflow OR "business process") AND ("function as a service" OR serverless)

**S4c.** Sensitivity route: agility block relaxed to workflow or business process, because the direct pilot variants S4a and S4b returned none. Operators: 5. Pilot count (21 September): 111. Export count (November): 131, in 2 files.

    ("enterprise resource planning" OR ERP) AND (workflow OR "business process") AND ("agentic AI" OR "AI agent")

**S5a.** Adds implementation or adoption (RQ3). Operators: 5. Pilot count (21 September): 53. Export count (November): 55, in 1 file.

    ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (implementation OR adoption)

**S5b.** Adds readiness or governance (RQ3). Operators: 5. Pilot count (21 September): 36. Export count (November): 38, in 1 file.

    ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (readiness OR governance)

**S5c.** Adds coordination or competence (RQ3). Operators: 5. Pilot count (21 September): 41. Export count (November): 43, in 1 file.

    ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (coordination OR competence)

**S5d.** Adds institution or regulation (RQ3). Operators: 5. Pilot count (21 September): 34. Export count (November): 36, in 1 file.

    ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND (institution OR regulation)

**Table A.1. Stream-level reconciliation**

| Stream | Raw | Unique with stream membership | Included at title and abstract | Included after full text | Of which read in full |
|---|---:|---:|---:|---:|---:|
| S1 | 422 | 372 | 29 | 26 | 10 |
| S2 | 152 | 56 | 7 | 7 | 3 |
| S3 | 51 | 50 | 2 | 1 | 0 |
| S4 | 131 | 131 | 16 | 14 | 9 |
| S5 | 172 | 57 | 7 | 7 | 3 |
| **Total** | **928** | **540 unique** | **46** | **40** | **19** |

Records belonging to several streams count in each of them, so the stream columns do not sum to the totals. Of the 540 unique records, 69 belong to more than one stream (13 to two, 55 to three, one to four). Of the 46 included at title and abstract, 8 do.

## A.4 Queries run only as pilots

Three pilot variants returned no results on 21 September 2026 and were not exported. They are recorded so that the absence of exports is explained.

**Table A.2. Pilot-only queries**

| Query | String | Pilot count |
|---|---|---:|
| S3b | (\"enterprise resource planning\" OR ERP) AND (\"business process agility\" OR \"process agility\") AND (\"serverless computing\" OR \"cloud function\") | 0 |
| S4a | (\"enterprise resource planning\" OR ERP) AND (\"business process agility\" OR \"process agility\") AND (\"agentic AI\" OR \"agentic artificial intelligence\") | 0 |
| S4b | (\"enterprise resource planning\" OR ERP) AND (\"business process agility\" OR \"process agility\") AND (\"AI agent\" OR \"autonomous AI\") | 0 |

## A.5 Provenance of the strings, and why 14 queries

The 14 strings are the strings tested in the pilot of 21 September 2026 and recorded in the pilot notes held in the evidence package. The strings entered in November were not saved with the exports. Their identity with the pilot strings is inferred from the export file names and from the counts: twelve of the 14 export counts are within three records of the pilot count, and the larger differences are in S1b (99 to 111) and S4c (111 to 131), sets that grow quickly because the literature is recent. The inference is reasonable but it is an inference.

The number of queries follows from the design. The eight-operator limit forced the S1 vocabulary into four complete sub-queries, which together form the S1 concept. For S2 to S5 the pilot plan keeps each string to five operators and tests one concept group per sub-query, so that the contribution of each group can be seen separately. S3 and S4 were also run in a sensitivity form because the direct intersections returned none or one record in the pilot. The reason for each query is given in Section A.3 and in the Query_Log sheet. The pilot plan asked for the title, abstract or keywords field "or the equivalent field exposed by the interface", so the wording of the protocol and the field actually used may differ, as Section A.6 shows.

## A.6 Retrieval behaviour observed

Three properties of the retrieved corpus are reported as findings about the search, not about the literature.

**Mismatch with the written strings.** Each string requires an enterprise-system term and a phenomenon term, and the protocol specified the title, abstract or keywords field. In the exports, 40 of the 540 unique records (7.4 per cent) carry an enterprise-system term in title, abstract or keywords, 14 carry a phenomenon term, none carries both, and 486 carry neither. The share with an enterprise-system term differs by query (S1a 15 of 247, 6.1 per cent; S1b 8 of 111; S4c 13 of 131; S3a, S5c none), so it is not stable across queries. Of the 376 archived documents, only 17 contain both an ERP term and a process-agility term anywhere in the full text. Neither a title-abstract-keyword search nor a full-text search with the written logic would therefore have produced this set.

**Probes on 21 December 2026.** To see how the interface behaves, S1a and S2a were run again in the general search box and in the title, abstract and keywords box. S1a returned 205 results in the general box and 2 in the title, abstract and keywords box. S2a returned 35 and 0. S1a without its brackets returned 4,560, which shows that the November strings must have been entered with brackets. The recorded November and pilot counts (247 and 245 for S1a, 52 and 50 for S2a) were higher than the general-box probe counts, and no screenshots of the November searches were kept. The cause of the mismatch is not established. The publisher then blocked further automated access from the research environment, so the re-run of all 14 queries could not be completed. The Rerun_Protocol sheet of the master workbook lists the permalink of each query in both boxes, so that a reader with access can complete it, and the first 100 DOIs of each result can be compared with the RIS exports.

**Stream redundancy.** All 56 unique records from S2 and all 57 from S5 also appear in S1. Because both streams add a conjunct to the S1 concept, a subset relationship is expected. S2 and S5 did not extend coverage, and the review does not claim five independent bodies of evidence.

These observations were used to interpret the evidence base. They did not permit a correction of the retrieval, and a corrected search is the first item on the research agenda in Chapter Five.

## A.7 Provenance of the document archive

The document archive contains 377 unique PDFs assembled from four upload routes. Deduplication was by SHA-256 hash, not by filename, because 120 files in the archive share only 76 distinct filenames. Files were matched to records by title verification at the document level. Automated token-coverage matching initially proposed 339 links; inspection showed that title tokens frequently occur in the reference lists of unrelated papers, and the count was rejected. Only links confirmed at title level were accepted, producing 21 verified full texts corresponding to included records. Four further full texts were obtained from open-access sources on 21 December 2026, so 25 included records were read in full.

The archive, the RIS exports and the matching record are retained in the evidence package and are not reproduced here. The screening register in Appendix B carries, for each record, the stream membership, the decision, the reason code and the full-text status.

---

**Data availability.** The evidence package is a public repository at https://github.com/Phil237/erp-agentic-ai-thesis-public, released as version v1.1 (tag v1.1-review-response). It contains the ScienceDirect export files, the screening register, the appraisal and extraction records, the scripts that recompute the counts and the master evidence workbook (Appendix B).
