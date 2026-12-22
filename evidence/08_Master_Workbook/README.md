# Master evidence workbook (thesis Appendix B)

`Master_Evidence_Workbook.xlsx` consolidates the logs behind the thesis in one file, one sheet per log. It supplements the individual files in `../03_Data_Sets` and does not replace them.

| Sheet | Content |
|---|---|
| README | Index and limits |
| Query_Log | The 14 executed ScienceDirect queries: exact strings, operator counts, dates, pilot and export counts, rationale, share of records carrying the query terms |
| Rerun_Protocol | Permalinks for re-running each query in both search boxes, with blank result cells for the reader |
| Probe_Results | Exploratory probes and pilot-only queries |
| Rerun_Results, Rerun_Titles, Rerun_Export_Only | Re-run of the 14 queries on 21 December 2026: per-query comparison with the November exports, every result listed, and the export entries that did not return |
| PRISMA_Counts, Stream_Reconciliation | Flow and per-stream counts |
| Screening_Register | 540 records with stream, query of origin, publication type, term flags, decision, reason and final status |
| Exclusion_Reasons | Title and abstract exclusion codes |
| Rescreen_Sample, Rescreen_Summary | Blind pass by an AI model on the 106 sampled records, an additional consistency check |
| Second_Pass, Second_Pass_Summary | Repeat screening of the 106 records by the author, with agreement and kappa |
| Reconciliation, Extra_Check | Decisions on the 28 disagreements and on records added after the keyword check |
| FullText_Retrieval | Route and outcome for each of the 52 records sought in full |
| Extraction, Appraisal | Findings and appraisal for the 22 full-text studies |
| ERP_Anchor | Explicit, incidental or no ERP anchor for each included study |
| Proposition_Trace, Robustness | Studies behind each proposition and how grades change under removal of weaker evidence |
| Change_Log | What changed in v1.1 and why |

`build_workbook.py` in `../04_Source_Code` regenerates the workbook from the register, the RIS-derived record file and the query strings (`executed_query_strings.json`).

The folder `rerun_21Dec2026` holds the screenshot of each results page, the saved title lists and the comparison script. Limits: results pages show no DOI, so records were matched on normalised title; the search box used in November was not recorded and is inferred from the re-run; 180 export entries did not return in December and the cause is not established.
