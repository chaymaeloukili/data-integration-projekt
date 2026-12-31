# Scripts

Python scripts that clean and check the data. They read from `data/raw/` and write to `data/processed/`.
Run every script from the main folder of the repository, for example `python scripts/q3_clean.py`.

| Script | What it does | Input | Output | Rules |
|---|---|---|---|---|
| `q1_clean.py` | Cleans the FFA key figures (Das Kinojahr) | `data/raw/ffa/ffa_kinojahr_key_figures_2021_2025.csv` | `q1_ffa_kinojahr_key_figures_2021_2025_clean.csv` | 8 |
| `q2_clean.py` | Cleans and joins the FFA visitor data (spending, age, gender, reach) | 3 files in `data/raw/ffa/` | `q2_ffa_visitors_clean.csv` | 6 |
| `q3_clean.py` | Cleans the FFA tickets, with a cleaning log | `data/raw/ffa/ffa_tickets_total_arthouse_2001_2025.csv` | `q3_ffa_tickets.csv` | 6 (7 after PR #41) |
| `q6_clean.py` | Cleans the Destatis population, keeps 2001–2025 | `data/raw/destatis/12411-0001_de.csv` | `q6_destatis_population.csv` | 9 |
| `timeline_check.py` | Checks the timeline files (does not change them) | `timeline_context.csv`, `price_ffa.csv` | – | 14 |
| `combined_dataset.py` | Joins Q3, Q6, the FFA price, the timeline and Q9 on `year` (`validate="one_to_one"`, `indicator=True`) and prints the match rate of each join | `q3_ffa_tickets.csv`, `q6_destatis_population.csv`, `price_ffa.csv`, `timeline_context.csv`, `q9_wikipedia_top_films_clean.csv` | `combined_dataset.csv` | 11 |
| `build_dataset.py` | Pipeline: runs all cleaning scripts, the timeline check, the join and the output check one after another, stops if one fails | all files above | all files in `data/processed/` | – |
| `check_outputs.py` | Checks all 8 files in `data/processed/`: file exists, column `year`, `year` is a whole number, rows × columns, all years, duplicates; counts missing values | `data/processed/` | – | 7 checks per file |
| `data_quality_report.py` | Generates a Markdown data quality report with row and column counts, data types, missing values per column and year ranges for all processed CSV files | `data/processed/*.csv` | `docs/data_quality_report.md` | – (descriptive report) |

Every rule is an `assert`: if a rule fails, the script stops with a message.

**Run everything:** `python scripts/build_dataset.py` rebuilds `data/processed/` from `data/raw/` in 7 steps: the cleaning scripts (Q1, Q2, Q3, Q6), the timeline check, the join (`combined_dataset.py`) and the output check (`check_outputs.py`). It ends with "Pipeline finished: all 7 steps passed".