# Master evidence workbook (thesis Annex 2)

`Master_Evidence_Workbook.xlsx` consolidates the logs behind the thesis in one file, one sheet per log. It supplements the individual files in `../03_Data_Sets` and does not replace them.

| Sheet | Content |
|---|---|
| README | Index and limits |
| Query_Log | The 14 executed ScienceDirect queries: exact strings, operator counts, dates, pilot and export counts, rationale, share of records carrying the query terms |
| Rerun_Protocol | Permalinks for re-running each query in both search boxes, with the status of each query and search box |
| Probe_Results | Exploratory probes and pilot-only queries |
| Rerun_Results, Rerun_Titles, Rerun_Export_Only | Re-run of the 14 queries on 21 December 2026: per-query comparison with the November exports, every result listed, and the export entries that did not return |
| PRISMA_Counts, Stream_Reconciliation | Flow and per-stream counts |
| Screening_Register | 540 records with stream, query of origin, publication type, term flags, decision, reason and final status |
| Exclusion_Reasons | Title and abstract exclusion codes |
| Rescreen_Sample, Rescreen_Summary | Earlier AI check of the 106 sampled records on shortened abstracts; superseded and not used in the thesis |
| Second_Pass, Second_Pass_Summary | AI-assisted consistency check of the 106 records on full available abstracts, reviewed and validated by the author, with agreement and kappa |
| Reconciliation, Extra_Check | Decisions on the 28 disagreements and on records added after the keyword check |
| FullText_Retrieval | Route and outcome for each of the 52 records sought in full |
| Extraction, Appraisal | Findings and appraisal for the 22 full-text studies |
| ERP_Anchor | Explicit, incidental or no ERP anchor for each included study |
| Proposition_Trace, Robustness | Studies behind each proposition and how grades change under removal of weaker evidence |
| Change_Log | What changed between versions and why |

The executed query strings are also given in `executed_query_strings.json`.

The folder `rerun_21Dec2026` holds the screenshot of each results page, the saved title lists and the comparison script. Limits: results pages show no DOI, so records were matched on normalised title; the search box used in November was not recorded and is inferred from the re-run; 180 export entries did not return in December and the cause is not established.
