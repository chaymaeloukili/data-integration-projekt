# Contributions

Who did what in this project. Each person fills in her own table, in chronological order.
Details are in the pull requests and in the Git history.


## Ülkü Arslan

| # | What | Where |
|---|---|---|
| 1 | Researched additional film datasets and checked their suitability and licensing conditions | Source research, group discussions |
| 2 | Explored Q1 cinema key figures and checked missing values, duplicates, data types and numerical consistency | notebooks/q1_ffa_kinojahr/q1_exploration.py |
| 3 | Cleaned Q1 and reduced the dataset from 15 to 8 columns while preserving all 5 yearly records | scripts/q1_clean.py |
| 4 | Fixed the Q1 script path, added 8 validation rules and documented the cleaning steps | #27, #28 |
| 5 | Tested duplicate year detection by intentionally breaking a validation rule | notebooks/q1_ffa_kinojahr/q1_validation_test.ipynb, #28 |
| 6 | Created the Q1 data dictionary with column descriptions, data types, units and limitations | docs/q1_data_dictionary.md, #28 |
| 7 | Reviewed the Q3 validation code and README and tested the cleaning script | #23, #26 |
| 8 | Removed the obsolete Q1 cleaning script and relocated and retested the validation notebook | #33 |
| 9 | Collected the team's data dictionary information and created the combined data dictionary | docs/data_dictionary.md, #35 |
| 10 | Extended the main README with data sources, reproduction instructions, cleaning steps, validation rules and known limitations | README.md, #35 |
| 11 | Combined Q1 and Q2 for sub-question 3 and validated the join | notebooks/combined/uf3_age_ticket_prices.ipynb, #43 |
| 12 | Analysed cinema ticket shares by age group, average age and ticket prices, including groupby and pivot tables | #43 |
| 13 | Created and exported UF3 visualisations and documented the findings and limitations | notebooks/combined/uf3_age_ticket_prices.png, #43 |
| 14 | Reviewed the UF1 analysis and visualisation | #39 |
| 15 | Updated the main README and completed the Q1 folder documentation | #53 |
| 16 | Prepared the World Café pitch on data cleaning and validation | Shared Google Drive |
| 17 | Reviewed the project contributions document | #66 |
| 18 | Resolved the AI_USAGE.md merge conflict in the UF3 branch | #43 |
| 19 | Created the World Café documentation template with sections for all five tables, participant rotations, Harvest and Next steps | world-cafe.md, #74, PR #75 |
| 20 | Created an automated data quality report analysing all processed CSV files, including dimensions, data types, missing values and year ranges | scripts/data_quality_report.py, docs/data_quality_report.md, #82, PR #83 |
| 21 | Created the main analysis notebook structure with introduction, data overview, UF1–UF5 placeholders, results table, 2026 forecast, research question, limitations and conclusion | notebooks/combined/main_analysis.ipynb, #92, PR #93 |

## Hafssa Zainou

| # | What | Where |
|---|---|---|

## Aqsa Shaikh

| # | What | Where |
|---|---|---|

## Chaymae Loukili

| # | What | Where |
|---|---|---|
| 1 | Chose the topic | README.md |
| 2 | Set up the repository, MIT licence, team rules and AI_USAGE.md with a table for each person | README.md, LICENSE, AI_USAGE.md, #1 |
| 3 | Searched the sources and checked their licences, made the source table | docs/sources/README.md, docs/sources/sources.csv |
| 4 | Wrote to the FFA, got permission and an extra file (Q8) | docs/sources/ffa_permission.md |
| 5 | Planned the project structure (raw and processed data, docs, team folders), decided what may be uploaded | team/, docs/, data/ |
| 6 | Transferred the FFA numbers from the PDFs into 8 CSV files, added the 2 Destatis files | data/raw/ffa/, data/raw/destatis/ |
| 7 | Revised the project scope and the research questions | README.md |
| 8 | Wrote AGENTS.md together with Aqsa | AGENTS.md, #16 |
| 9 | Explored Q3 (tickets): observations, questions, ideas for the analysis and hypotheses | notebooks/q3_ffa_tickets/01_explore.ipynb |
| 10 | Suggested the timeline after exploring the ticket data (built by Aqsa and Hafssa) | docs/meetings/ (14.11.2026) |
| 11 | Cleaned Q3 and added validation rules | notebooks/q3_ffa_tickets/, scripts/q3_clean.py, #23, #26 |
| 12 | Led the meetings and wrote the protocol of 14.11.2026 | docs/meetings/ |
| 13 | Reviewed the cleaning and documentation of the others and asked for fixes | Pull requests, e.g. #43, #44, #53 |
| 14 | Q3 cleaning log, 7th rule and a failing rule test | #41 |
| 15 | Sub-question 1: cinema visits per person, chart | #39 |
| 16 | Completed all folder READMEs and indexes, wrote the contributing guide and the pull request template | CONTRIBUTING.md, .github/, #55 |
| 17 | Check script for all processed files | scripts/check_outputs.py, #57 |
| 18 | Pipeline that rebuilds all processed files | scripts/build_dataset.py, #59 |
| 19 | requirements.txt and .gitignore | #62 |
| 20 | Collected the five World Café pitches and made one guide with the numbers checked against the repository | shared with the team (PDF) |
| 21 | Coordination: regular check-ins and status updates, split the tasks, checked the work of the others and pointed out what had to be improved, planned the tasks and deadlines, merged pull requests | Pull requests, issues, group chat |