# Notebooks

Jupyter notebooks for the project. Every source has its own folder. The cleaning steps are also saved as scripts in [`scripts/`](../scripts/README.md), so they can be run again from the raw data.

## Steps

| Step | What happens | Where |
|---|---|---|
| 1 · Explore | Look at the raw data: columns, years, units, missing values, problems | one folder per source |
| 2 · Clean | Clean the data, check it with validation rules (`assert`) and save it to `data/processed/` | one folder per source + `scripts/` |
| 3 · Combine | Join all cleaned files on `year`, check the join (match rate) and profile the combined dataset | [`combined/`](combined/README.md) |
| 4 · Sub-questions | One notebook per sub-question: table with `groupby()`, one sentence with a number, one chart | `combined/` |
| 5 · Main notebook | All sub-questions, tests and the answer to the main question in one notebook | `main_analysis.ipynb` (later) |

> **Current status (17.12.2026):** Steps 1 and 2 are done for Q1, Q2, Q3, Q6, Q9 and the timeline. Step 3: the join is done (`combined_dataset.csv`, 25 × 12), the profile is in progress. Sub-questions 1 and 3 are in review.

## Folders

| Folder | Source | Raw data | Script | Cleaned data (`data/processed/`) |
|---|---|---|---|---|
| [q1_ffa_kinojahr](q1_ffa_kinojahr/README.md) | Q1 FFA, Das Kinojahr 2025 | `data/raw/ffa/` | `q1_clean.py` | `q1_ffa_kinojahr_key_figures_2021_2025_clean.csv` |
| [q2_ffa_visitors](q2_ffa_visitors/README.md) | Q2 FFA, Kinobesucher\*innen 2025 | `data/raw/ffa/` | `q2_clean.py` | `q2_ffa_visitors_clean.csv` |
| [q3_ffa_tickets](q3_ffa_tickets/README.md) | Q3 FFA, Vom Film zum Kinoerlebnis | `data/raw/ffa/` | `q3_clean.py` | `q3_ffa_tickets.csv` |
| [q6_destatis_population](q6_destatis_population/README.md) | Q6 Destatis, population | `data/raw/destatis/` | `q6_clean.py` | `q6_destatis_population.csv` |
| [q9_wikipedia_films](q9_wikipedia_films/README.md) | Q9 Wikipedia, highest-grossing films in Germany (scraped) | `data/raw/wikipedia/` | in the notebook | `q9_wikipedia_top_films_clean.csv` |
| [timeline](timeline/README.md) | Reasons and context for each year (FFA + external events) | [`docs/sources/timeline/`](../docs/sources/timeline/README.md) | `timeline_check.py` (checks only) | `timeline_context.csv`, `price_ffa.csv` |
| [combined](combined/README.md) | All sources joined on `year` | `data/processed/` | `combined_dataset.py` | `combined_dataset.csv` |
| letterboxd | Kaggle, Letterboxd (decision on 19.12.2026: keep or remove) | `data/raw/kaggle/` | – | – |

## Rules

- Never change files in `data/raw/`.
- The year column is called `year` in every cleaned file.
- Column names: English, lower case, with underscore.
- Write short notes in the notebook: what you changed and why.
- Charts: the title states the finding, axes with units, y-axis starts at 0, source below the chart, saved from code.