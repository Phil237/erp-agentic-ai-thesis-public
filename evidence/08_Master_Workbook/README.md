# Master evidence workbook (thesis Appendix B)

`Master_Evidence_Workbook.xlsx` consolidates the logs behind the thesis in one file, one sheet per log. It supplements the individual files in `../03_Data_Sets` and does not replace them.

| Sheet | Content |
|---|---|
| README | Index and limits |
| Query_Log | The 14 executed ScienceDirect queries: exact strings, operator counts, dates, pilot and export counts, rationale, share of records carrying the query terms |
| Rerun_Protocol | Permalinks for re-running each query in both search boxes, with blank result cells for the reader |
| Probe_Results | Probes of 21 December 2026 and pilot-only queries |
| PRISMA_Counts, Stream_Reconciliation | Flow and per-stream counts |
| Screening_Register | 540 records with stream, query of origin, publication type, term flags, decision, reason and final status |
| Exclusion_Reasons | Title and abstract exclusion codes |
| Rescreen_Sample, Rescreen_Summary | Blind second pass on 106 records (AI-assisted consistency check) with agreement and kappa |
| FullText_Retrieval | Route and outcome for each of the 46 records sought in full |
| Extraction_19, Appraisal_19 | Findings and appraisal for the 19 full-text studies |
| ERP_Anchor | Explicit, incidental or no ERP anchor for each included study |
| Proposition_Trace, Robustness | Studies behind each proposition and how grades change under removal of weaker evidence |
| Change_Log | What changed in v1.1 and why |

`build_workbook.py` in `../04_Source_Code` regenerates the workbook from the register, the RIS-derived record file and the query strings (`executed_query_strings.json`).

Limit: the re-run of the 14 queries could not be completed on 21 December 2026 because the publisher blocked access. The Rerun_Protocol sheet is provided so that the re-run can be completed and checked against the exports.
