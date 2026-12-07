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
| 03_Data_Sets | Data sets | Screening register for all 540 unique records, counts, stream summary, PRISMA table, appraisal and extraction tables for the 18 full-text studies, and the ScienceDirect search exports |
| 04_Source_Code | Source code | Script that recomputes every count from the register, and the scripts that produce the figures and the typeset thesis |
| 05_Presentation_Feedback | Other materials | Feedback from the RaTSiF-2026 presentation and the action taken |
| 06_Version_History | Other materials | Full commit log of the project repository, 25 August 2026 onward |
| 07_Grey_Literature_Log | Other materials | Practitioner sources identified for the comparison in Chapter Four, with their status |

The manuscript (Introduction and Chapters One to Three, appendices, figures and the Chapter Four and Five outline) is in `../manuscript`. Early protocol and search-design drafts are in `../preparation_record`.

## How to check the numbers

1. Open a terminal in this folder.
2. Run `python3 04_Source_Code/verify_counts.py`.
3. The script reads `03_Data_Sets/Screening_Register_540.csv` and prints 540 records screened, 46 included and 494 excluded at title and abstract, the exclusion codes, 21 full texts retrieved, 25 not retrieved, 3 excluded at full text and 43 studies included.

The same figures appear in Chapter One, Appendix D and Figure 1.1 of the thesis.

## What is not included

Full-text PDFs of the articles are not included because they are published under the copyright of their publishers. The register lists each record with its DOI so that each article can be retrieved.

## Notes on the record

1. The register was rebuilt from the original ScienceDirect exports for the thesis, and the counts reported in earlier correspondence (30 November 2026) were replaced by the reconciled counts above. The supervision log records this correction.
2. Two weaknesses in the search itself are documented in Chapter One: the queries matched any term and not all terms, so only 7 per cent of retrieved records contain an ERP term, and two of the five streams added no unique records.
3. Twenty-five of the 43 included studies could not be retrieved in full text and are assessed at abstract level. The thesis marks every finding that depends on them.
4. Software tools used: Python (pandas, matplotlib), pandoc and WeasyPrint for typesetting, git and GitHub for version history, and Google Drive for sharing drafts. Generative AI assistance was used in preparing the register, the analysis scripts and the drafts. The author reviewed and takes responsibility for the content. This statement should be checked against the institution's policy on the use of AI before submission.
