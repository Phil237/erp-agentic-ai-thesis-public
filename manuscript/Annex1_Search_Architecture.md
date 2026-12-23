# **ANNEX 1: SEARCH ARCHITECTURE, QUERIES AND RETRIEVAL LOG**

## **Annex 1-1 Database and access**

Table 8 gives the database and access settings.

table 8

Database and access settings

| **Item** | **Value** |
|:---|:---|
| Formal database | ScienceDirect (Elsevier) |
| Supplementary source available | Academic Complete (not used to extend the record set) |
| Scopus | Institutional access not verified; not used |
| EBSCO | Unavailable; not used |
| Interface | Advanced Search form |
| Field specified in the protocol | Title, abstract or keywords |
| Box used on the retrieval dates | Not recorded at the time; the general terms box on the evidence of the re-run (Section 1-6) |
| Evidence window | 2020 to 2026, applied as the year filter |
| Retrieval dates | 25 to 28 November 2026 (pilot of the strings on 21 September 2026) |
| Export format | RIS, up to 100 records per file |
| Full detail per query | Master evidence workbook (Annex 2), sheet Query_Log |

The interface allows at most eight Boolean operators per search field. S1 uses eight in each of its four sub-queries. S2 to S5 use five. Wildcards were not accepted by the interface in the pilot, so none were used, and plural and variant forms were therefore not systematically captured. This is a limitation of the executed search.

## **Annex 1-2 Stream structure**

Table 9 sets out the structure of the five search streams.

table 9

Search stream structure

| **Stream** | **Research question** | **Concept added to the enterprise-system block and the phenomenon block** |
|:---|:---|:---|
| S1 | RQ1 | Core phenomenon: ERP and enterprise-system terms with process agility, flexibility, adaptability, reconfiguration and adaptation terms |
| S2 | RQ2 | Technological or IT capability; integration or interoperability; automation or orchestration |
| S3 | RQ2 | Function as a service or serverless; sensitivity route with workflow or business process in place of the agility block |
| S4 | RQ2 | Agentic AI or AI agent; sensitivity route with workflow or business process in place of the agility block |
| S5 | RQ3 | Implementation or adoption; readiness or governance; coordination or competence; institution or regulation |

Citation chaining was planned as a supplementary route. It was not carried out, and no record entered the review from any source other than the 14 queries.

## **Annex 1-3 Reconstructed search queries**

Fourteen queries were run and exported as eighteen files. Each string below is reconstructed from the pilot record and export evidence, with its grouping brackets. Counts are raw records before deduplication.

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

Table 10 reconciles the record counts by stream.

table 10

Stream-level reconciliation

| **Stream** | **Raw** | **Unique with stream membership** | **Included at title and abstract** | **Included after full text** | **Of which read in full** |
|:---|:---|:---|:---|:---|:---|
| S1 | 422 | 372 | 35 | 30 | 13 |
| S2 | 152 | 56 | 8 | 8 | 4 |
| S3 | 51 | 50 | 2 | 1 | 0 |
| S4 | 131 | 131 | 16 | 14 | 9 |
| S5 | 172 | 57 | 8 | 8 | 4 |
| **Total** | **928** | **540 unique** | **52** | **44** | **22** |

Records belonging to several streams count in each of them, so the stream columns do not sum to the totals. Of the 540 unique records, 69 belong to more than one stream (13 to two, 55 to three, one to four). Of the 52 included at title and abstract, 9 do.

## **Annex 1-4 Queries run only as pilots**

Three pilot variants returned no results on 21 September 2026 and were not exported. They are recorded so that the absence of exports is explained. Table 11 lists the queries run only as pilots.

table 11

Pilot-only queries

| **Query** | **String** | **Pilot count** |
|:---|:---|:---|
| S3b | ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND ("serverless computing" OR "cloud function") | 0 |
| S4a | ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND ("agentic AI" OR "agentic artificial intelligence") | 0 |
| S4b | ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND ("AI agent" OR "autonomous AI") | 0 |

## **Annex 1-5 Provenance of the strings, and why 14 queries**

The 14 strings are the strings tested in the pilot of 21 September 2026 and recorded in the pilot notes held in the evidence package. The strings entered in November were not saved with the exports. Their identity with the pilot strings is inferred from the export file names and from the counts: twelve of the 14 export counts are within three records of the pilot count, and the larger differences are in S1b (99 to 111) and S4c (111 to 131), sets that grow quickly because the literature is recent. The inference is reasonable but it is an inference.

The number of queries follows from the design. The eight-operator limit forced the S1 vocabulary into four complete sub-queries, which together form the S1 concept. For S2 to S5 the pilot plan keeps each string to five operators and tests one concept group per sub-query, so that the contribution of each group can be seen separately. S3 and S4 were also run in a sensitivity form because the direct intersections returned none or one record in the pilot. The reason for each query is given in Section 1-3 and in the Query_Log sheet. The pilot plan asked for the title, abstract or keywords field “or the equivalent field exposed by the interface”, so the wording of the protocol and the field actually used differ, as Section 1-6 shows.

## **Annex 1-6 Retrieval behaviour observed**

Three properties of the retrieved corpus are reported as findings about the search, not about the literature.

**Mismatch with the intended field restriction.** The reconstructed search strings pair enterprise-system terms with process-related terms; S3c and S4c relax the phenomenon block. Literal metadata flags are not a test of the search engine’s matching algorithm. Forty of 540 unique records (7.4 per cent) flagged an enterprise term, 14 a phenomenon term, none both and 486 neither. The enterprise-term share was 6.1 per cent in S1a (15/247) and 15.9 per cent in S1c (7/44).

**Rerun on 21 December 2026.** All 14 reconstructed queries were rerun under institutional access using the Advanced Search general terms box and the 2020–2026 year filter. S1a and S2a were also tested in the narrower title, abstract and keywords field, yielding two and zero results respectively. Titles were normalised for matching because the results pages did not display DOIs. Query-specific settings and screenshots were retained in the evidence package. Table 12 compares the re-run with the November exports.

table 12

Re-run of 21 December 2026 compared with the November exports

| **Query** | **Export records** | **Re-run results** | **Titles in both** | **In export only** | **In re-run only** |
|:---|:---|:---|:---|:---|:---|
| S1a | 247 | 205 | 203 | 43 | 0 |
| S1b | 111 | 100 | 98 | 13 | 2 |
| S1c | 44 | 35 | 35 | 9 | 0 |
| S1d | 20 | 17 | 17 | 3 | 0 |
| S2a | 52 | 35 | 35 | 17 | 0 |
| S2b | 56 | 37 | 37 | 19 | 0 |
| S2c | 44 | 33 | 33 | 11 | 0 |
| S3a | 1 | 1 | 1 | 0 | 0 |
| S3c | 50 | 50 | 46 | 0 | 0 |
| S4c | 131 | 125 | 116 | 12 | 5 |
| S5a | 55 | 37 | 37 | 18 | 0 |
| S5b | 38 | 26 | 26 | 12 | 0 |
| S5c | 43 | 31 | 31 | 12 | 0 |
| S5d | 36 | 25 | 25 | 11 | 0 |
| Total | 928 | 757 | 740 | 180 | 7 |

Counts of titles are distinct within each query. The 928 raw export entries represent 920 distinct query/title pairs; the 757 raw rerun results represent 747 distinct pairs. Of those, 740 match the exports (99.1 per cent), 180 November pairs are missing and seven rerun pairs are new. Eleven of the 180 missing pairs correspond to studies among the 52 records included at title and abstract; 68 globally distinct export-only titles were identified, including 62 Emerald journal articles. The cause of the mismatch was not established. Results support the inference that the general box was used, but the original field remains unverified. The seven new query/title pairs (six globally distinct titles) were not screened and are not part of the evidence base; the rerun was a reproducibility check, not a replacement search.

**Stream redundancy.** All 56 unique records from S2 and all 57 from S5 also appear in S1. Because both streams add a conjunct to the S1 concept, a subset relationship is expected. S2 and S5 did not extend coverage, and the review does not claim five independent bodies of evidence.

These observations were used to interpret the evidence base. They do not correct the retrieval, and a corrected search in the title, abstract and keywords field, in more than one database, is the first item on the research agenda in the Conclusion.

## **Annex 1-7 Provenance of the document archive**

The archive of 377 unique PDFs was deduplicated by file hash and matched to records by verified title and DOI where available. Twenty-six matching reports reached full-text assessment, 22 from the ScienceDirect batches and four from web-title retrieval (R019, R099, R356 and R454; R454 is an author manuscript). Four additional verified open-access reports were obtained on 21 December, yielding 30 assessed full texts. The search exports alone define the record set; the archive supplied documents rather than additional records. Detailed archive reconciliation remains in the evidence package.

The archive, the RIS exports and the matching record are retained in the evidence package and are not reproduced here. The screening register in Annex 2 carries, for each record, the stream membership, the decision, the reason code and the full-text status.

**Data availability.** The ScienceDirect export files, the screening register, the appraisal and extraction records, the scripts that recompute the counts and the master evidence workbook (Annex 2) are available at https://github.com/Phil237/erp-agentic-ai-thesis-public.
