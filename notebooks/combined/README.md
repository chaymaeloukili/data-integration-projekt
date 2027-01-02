# Combined – all sources joined on `year`

This folder brings the cleaned sources together. Every cleaned file has one row per year, so all files are joined on `year`.

## What goes here

| Step | What happens | Who | Status |
|---|---|---|---|
| 3 · Combine | Join the cleaned files on `year` with `merge(..., validate="one_to_one", indicator=True)`, check the match rate and save the combined dataset to `data/processed/` | Hafssa | done (#60) |
| 3 · Profile | Describe the combined dataset: what one row is, rows × columns, years, data types, missing values per column and why, `describe()` | Aqsa | done (#60) |
| 4 · Sub-questions | One notebook per sub-question: table with `groupby()` or `pivot_table()`, one sentence with a number, one chart | everyone | UF 1, UF 3 and UF 5 done, UF 4 in review |

## Input

All cleaned files in [`data/processed/`](../../data/processed/README.md). Data dictionary: [`docs/data_dictionary.md`](../../docs/data_dictionary.md).

## Rules for the join

- Key: `year` (2001–2025). Check with `validate` that every year appears only once.
- Use `indicator=True` and report how many rows matched and why some did not (for example Q1 only has 2021–2025).
- Never fill missing years with 0.

## Files

| File | What it does |
|---|---|
| `combined_dataset.ipynb` | Shows each step of the join: key, timeline turned into one row per year, match rate, what had to be aligned, checks, one rule failing on purpose, profile |
| [`scripts/combined_dataset.py`](../../scripts/combined_dataset.py) | The join as a script, so the pipeline can run it again |
| `uf5_streaming_launch.ipynb` | UF 5: cinema visits per person before and after the streaming launch (2014), with chart `uf5_streaming_launch.png` |
| `uf4_blockbuster_years.ipynb` | UF 4: joins visits per person with the Wikipedia top films, compares top film years with other years (deviation from the 2001–2019 trend, check with neighbouring years), Mann-Whitney U test and a regression model with four sensitivity variants |
| `uf4_blockbuster_years.png` | Chart: deviation from the trend per year, 2001–2019 |
| `uf4_visits_2001_2025.png` | Chart: visits per person 2001–2025 with trend, top film years and COVID years |
| `forecast_2026.ipynb` | Forecast of visits per person and tickets for 2026 with two linear models (trend 2001–2019 and recovery 2022–2025) and a 95 % range |
| `forecast_2026.png` | Chart: real visits per person, both model lines and the forecast for 2026 with error bars |

## Data

| | File | Content |
|---|---|---|
| Input | `data/processed/`: `q3_ffa_tickets.csv`, `q6_destatis_population.csv`, `price_ffa.csv`, `timeline_context.csv`, `q9_wikipedia_top_films_clean.csv` | 25, 25, 25, 118 and 25 rows |
| Output | `data/processed/combined_dataset.csv` | 25 rows × 14 columns, 2001–2025, one row per year |

Columns: `year`, `tickets_total_million`, `population`, `tickets_per_capita`, `price_eur_ffa`, `price_ffa_source`, `ffa_reason`, `ffa_reason_type`, `ffa_citation`, `ffa_note`, `n_clues`, `n_stated_by_source`, `top_films_released`, `top_films_titles`

## Match rate

All five joins match 25 of 25 years, no year is left over on either side.

| Join | Both | Only left | Only right |
|---|---|---|---|
| Q3 tickets + Q6 population | 25 | 0 | 0 |
| + FFA price | 25 | 0 | 0 |
| + FFA reason (timeline) | 25 | 0 | 0 |
| + number of clues (timeline) | 25 | 0 | 0 |
| + Q9 top films (Wikipedia) | 25 | 0 | 0 |

## What had to be aligned

- **Units:** tickets in millions, population in persons: `tickets_per_capita = tickets_total_million × 1,000,000 / population`
- **Reference date:** population on 31 December, tickets for the whole year
- **Granularity:** the timeline has several rows per year. The FFA reason (one per year) is joined as it is, the other clues are counted per year (`n_clues`, `n_stated_by_source`; `background` rows are not counted)
- **Population source:** only Q6 (Destatis); Q1 `population_ffa` differs in 2022 and 2023

## Validation

11 rules in `scripts/combined_dataset.py`: expected columns, 25 years, unique year, all years 2001–2025, no missing values in the number columns, an FFA reason for every year, tickets per person between 0.3 and 3, and for Q9: no negative number of top films, 12 top films in total, no titles in years without a top film, titles in every top-film year. The notebook adds the year 2025 a second time to a copy, and the rules stop it ("expected 25 years").

## How to run

From the main folder:

    python scripts/combined_dataset.py

Or open `combined_dataset.ipynb` and run all cells.

## Known issues

- Census corrections in 2011 and 2022 change the population, not the tickets: tickets per person rise slightly in 2011 only because of the lower population count.
- The timeline gives clues, not proof of causes. Only `ffa_reason_type == "stated_by_source"` means the FFA names the reason itself.
- Q1 (2021–2025) and Q2 (2003–2025) are not joined yet; whether they are added is decided after the World Café. If they are added, missing years stay empty, not 0.
- Q9: only the number of top films and their titles per year are joined. The all-time admissions are left out, because they count visits over all years, not in one year.