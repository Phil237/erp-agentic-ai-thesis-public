# Evidence of the master thesis implementation process and results

Author: Ajugonyi Ekwebe Phelim
Programme: Master of Management of Information Systems, Transport and Telecommunication Institute (TSI)
Supervisor: Dr Aleksandrs Popovs
Thesis: ERP-Enabled Process Agility: A Systematic Literature Review of How Technology and Organisational Conditions Shape the Adaptability of ERP-Supported Business Processes

This folder is provided as supplementary material to the thesis, as requested by the institution. It shows how the thesis was developed and where its numbers come from.

## Contents

| Folder | Institution category | What it holds |
|---|---|---|
| 01_Preparation_Plan | Thesis preparation plan | Stages, dated progress record, remaining plan |
| 02_Supervision_Log | Meeting notes with supervisors | Dated summary of each written supervision exchange and what was decided |
| 03_Data_Sets | Data sets | Screening register for all 540 unique records, counts, stream summary, PRISMA table, appraisal and extraction tables for the 22 full-text studies, and the ScienceDirect search exports |
| 04_Source_Code | Source code | Script that recomputes every count from the register, and the script that draws the figures |
| 05_Presentation_Feedback | Other materials | Feedback from the RaTSiF-2026 presentation and the action taken |
| 06_Version_History | Other materials | Full commit log of the project repository, 25 August 2026 onward |
| 07_Grey_Literature_Log | Other materials | Practitioner sources identified for the comparison in Chapter Four, with their status. These are not part of the evidence base |
| 08_Master_Workbook | Data sets | One spreadsheet with every log in a separate sheet (thesis Annex 2) |

The manuscript (Introduction to Conclusion, annexes and figures) is in `../manuscript`. Early protocol and search-design drafts are in `../preparation_record`.

## How to check the numbers

1. Open a terminal in this folder.
2. Run `python3 04_Source_Code/verify_counts.py`.
3. The script reads `03_Data_Sets/Screening_Register_540.csv` and prints 540 records screened, 52 included and 488 excluded at title and abstract, the exclusion codes, 30 reports read in full, 22 not retrieved, 8 excluded at full text and 44 studies included (22 full text, 22 abstract level), and asserts each of these values.

The same figures appear in Chapter One, Annex 4 and Figure 2 of the thesis.

## What is not included

Full-text PDFs of the articles are not included because they are published under the copyright of their publishers. The register lists each record with its DOI so that each article can be retrieved.

## Notes on the record

1. The register was rebuilt from the original ScienceDirect exports for the thesis, and the counts reported in earlier correspondence (30 November 2026) were replaced by the reconciled counts above. Version 1.1 (21 December 2026) recomputed every count again from the exports and the register, and changed several of them; Chapter One, Annex 1 and the workbook change log list what changed.
2. Search behaviour is documented in Chapter One and Annex 1. A re-run of the 14 strings on 21 December 2026 reproduced 740 of its 757 results from the November exports, but not 180 of the 928 export entries, and indicates that the searches were run in the general terms box and not in the title, abstract and keywords field of the protocol. This explains why only 40 of 540 records carry an ERP or enterprise-system term in title, abstract or keywords. The box used in November was not recorded, so the explanation is an inference. Screenshots and title lists are in `08_Master_Workbook/rerun_21Dec2026`.
3. Twenty-two of the 44 included studies could not be retrieved in full text and are assessed at abstract level. The thesis marks every finding that depends on them. Four of the full texts read were obtained from open-access sources on 21 December 2026; one was included and three were excluded.
4. The consistency of the screening decisions was checked on a sample of 106 records. The check was AI-assisted: a model screened the titles, available abstracts and keywords without sight of the first decisions, and the author reviewed the suggestions, consulted a subset of abstracts and decided the outcomes (agreement 0.74, kappa 0.47; 28 disagreements reconciled). A keyword check of other exclusions added four records and was not exhaustive. This is not independent dual screening.
5. Software tools used: Python (pandas, matplotlib, openpyxl), LibreOffice for PDF conversion, git and GitHub for version history, and Google Drive for sharing drafts. Generative AI was used as an assistant, as described in the declaration in the thesis. The author reviewed the AI-assisted work and takes responsibility for the content.
