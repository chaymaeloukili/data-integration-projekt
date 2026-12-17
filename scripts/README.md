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
| `combined_dataset.py` | Joins Q3, Q6, the FFA price and the timeline on `year` (`validate="one_to_one"`, `indicator=True`) and prints the match rate of each join | `q3_ffa_tickets.csv`, `q6_destatis_population.csv`, `price_ffa.csv`, `timeline_context.csv` | `combined_dataset.csv` | 7 |

Every rule is an `assert`: if a rule fails, the script stops with a message.

**Later:** `build_dataset.py` (pipeline: runs all cleaning scripts and builds the combined dataset) and `check_outputs.py` (checks all files in `data/processed/`).