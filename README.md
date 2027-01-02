# Cinema Visits in Germany (2001–2025)

Group project for the module DIS 3.3 Data Integration (Timo Breuer), TH Köln, winter semester 2026/27.

> **Status:** Work in progress – Milestone 2. Base datasets have been explored, cleaned and validated. Dataset integration, profiling and research question analyses are in progress.

## Topic

We look at how cinema visits in Germany have changed since 2001: the rise of streaming, the COVID-19 closures and the recovery afterwards. We combine data on cinema visits, streaming, population and films by year.

## Research question

**How will movie attendance in Germany change by 2026?**

| # | Sub-question | Data |
|---|---|---|
| 1 | How did cinema attendance per person change from 2001 to 2025, and where are the breaks in the trend (e.g. 2014, 2020)? | Q3, Q6, timeline |
| 2 | Is streaming replacing cinemas, or are both growing side by side? How did spending on cinema and streaming change from 2003 to 2025? | Q2 |
| 3 | Who is returning to cinemas after the pandemic? How did age groups and ticket prices change from 2021 to 2025? | Q2, Q1 |
| 4 | Do years with an all-time top film have more cinema visits per person than other years? | Q3, Q6, Q9 (Wikipedia top films) |
| 5 | How did cinema attendance change before and after the launch of Netflix and Amazon Prime Video in Germany (2014)? The COVID-19 years are excluded. | Q3, Q6 |

## Data sources

| ID | Source | Publisher | Years | Licence |
|---|---|---|---|---|
| Q1 | Das Kinojahr 2025 | FFA (German Federal Film Board) | 2021–2025 | Permission from the FFA |
| Q2 | Kinobesucher\*innen 2025 | FFA | 2003–2025 | Permission from the FFA |
| Q3 | Vom Film zum Kinoerlebnis (2026) | FFA | 2001–2025 | Permission from the FFA |
| Q6 | Population, Germany (12411-0001) | Destatis | 1950–2025 | dl-de/by-2-0 |
| – | Letterboxd Movie Rating | Kaggle | until approx. 2021 | CC BY 4.0 |
| – | Timeline of events | various | 2001–2025 | see sources |
| Q9 | List of highest-grossing films in Germany | Wikipedia | 2001–2025 | CC BY-SA |

The FFA allowed us to use and publish their numbers with the source ([permission](docs/sources/ffa_permission.md)). The FFA PDFs are not uploaded.
All sources, limitations and possible bias: [docs/sources](docs/sources/README.md)

## Dataset Preparation and Documentation

The following sections describe the origin, reproduction,
cleaning steps and limitations of each prepared dataset.

## Data Dictionaries

- [Combined Data Dictionary](docs/data_dictionary.md)
- [Q1 – FFA Cinema Key Figures](docs/q1_data_dictionary.md)
- [Q6 – Destatis Population](docs/q6_data_dictionary.md)
- [Timeline Data Dictionary](docs/timeline_data_dictionary.md)

### Q1 – FFA Cinema Key Figures

- **Source:** [FFA – Das Kinojahr](https://www.ffa.de/broschueren.html)
- **Licence:** Permission from the FFA.
- **Period:** 2021–2025.
- **Rebuild:** `python scripts/q1_clean.py`
- **Output:** `data/processed/q1_ffa_kinojahr_key_figures_2021_2025_clean.csv`

**Cleaning steps:**

- Checked missing values, duplicates and data types.
- Removed seven columns not required for the analysis.
- Reduced the dataset from 15 to 8 columns.
- Preserved all five yearly records.
- Added eight assert validation rules.
- Tested duplicate year detection in a notebook.
- Checked consistency between revenue, tickets and ticket prices.

**Known problems:**

- The original values come from PDF reports.
- Average ticket prices are rounded.
- The definition of cinemas changed in 2025.
- FFA population values differ from Destatis values.

**Data dictionary:** [Q1 Data Dictionary](docs/q1_data_dictionary.md)

### Q2 – FFA Cinema Visitors

- **Source:** FFA, Kinobesucher*innen 2025.
- **Licence:** Permission from the FFA.
- **Period:** 2003–2025.
- **Rebuild:** `python scripts/q2_clean.py`
- **Output:** `data/processed/q2_ffa_visitors_clean.csv`

**Cleaning steps:**

- Combined yearly spending and cinema visitor data.
- Removed redundant metadata columns.
- Renamed the panel ticket column.
- Added a column describing the survey population.
- Preserved missing historical values.
- Retained all 23 yearly records.
- Created a dataset with 24 columns.
- Added six validation rules.

**Known problems:**

- Values are estimates based on a panel survey.
- Survey coverage changed in 2019.
- Some indicators are only available from 2015 or 2021.
- Missing values do not mean zero.
- Age percentages may differ slightly from 100% due to rounding.

**Data dictionary:** [Combined Data Dictionary](docs/data_dictionary.md)

### Q3 – FFA Cinema Tickets

- **Source:** FFA, Vom Film zum Kinoerlebnis (2026).
- **Licence:** Permission from the FFA.
- **Period:** 2001–2025.
- **Rebuild:** `python scripts/q3_clean.py`
- **Output:** `data/processed/q3_ffa_tickets.csv`

**Cleaning steps:**

- Removed four unnecessary columns.
- Retained year and official ticket numbers.
- Produced a dataset with 25 rows and 2 columns.
- Checked missing values and unique years.
- Added six assert validation rules.
- All validation rules passed.

**Known problems:**

- Ticket values are rounded to 0.1 million.
- The definition of arthouse cinemas changed in 2009.
- Arthouse cinema variables were therefore excluded.

**Data dictionary:** [Combined Data Dictionary](docs/data_dictionary.md)

### Q6 – Destatis Population

- **Source:** [Destatis – GENESIS-Online, table 12411-0001](https://genesis.destatis.de/datenbank/online/statistic/12411/table/12411-0001)
- **Licence:** [dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0).
- **Citation:** © Statistisches Bundesamt (Destatis), 2026.
- **Period:** 2001–2025.
- **Rebuild:** `python scripts/q6_clean.py`
- **Output:** `data/processed/q6_destatis_population.csv`

**Cleaning steps:**

- Read the CSV using the correct encoding and separator.
- Excluded metadata and header/footer information.
- Converted dates into calendar years.
- Filtered the original period of 1950–2025
  to the research period of 2001–2025.
- Retained year and population.
- Produced 25 yearly records and 2 columns.
- Added nine validation rules.

**Known problems:**

- Census corrections cause breaks in 2011 and 2022.
- Destatis and FFA population figures differ.
- Use Destatis population for tickets per capita.

**Data dictionary:** [Combined Data Dictionary](docs/data_dictionary.md)

### Q9 – Wikipedia Top Films

- **Source:** [List of highest-grossing films in Germany](https://en.wikipedia.org/wiki/List_of_highest-grossing_films_in_Germany)
- **Licence:** CC BY-SA.
- **Retrieval date:** 12.12.2026.
- **Period:** 2001–2025.
- **Rebuild:** Run `notebooks/q9_wikipedia_films/q9_scrape.ipynb`
  from top to bottom using the saved HTML file.
- **Output:** `data/processed/q9_wikipedia_top_films_clean.csv`

**Cleaning steps:**

- Extracted the all-time top 30 films.
- Removed 18 films released before 2001.
- Converted rank and admissions into integer values.
- Aggregated the remaining 12 films by release year.
- Produced 25 yearly records and 4 columns.
- Added eleven assert validation rules.

**Known problems:**

- The dataset only includes the all-time top 30 films.
- Admissions are assigned to the release year,
  although they may occur over several years.
- The list provides context, not annual ticket sales.
- Wikipedia content may change over time.

**Data dictionary:** [Combined Data Dictionary](docs/data_dictionary.md)

### Timeline and FFA Ticket Prices

- **Sources:** FFA reports and documented external sources.
- **Licence:** FFA permission and individual external
  source conditions.
- **Period:** 2001–2025.
- **Files:**
  - `data/processed/timeline_context.csv`
  - `data/processed/price_ffa.csv`
- **Join example:** `python docs/sources/timeline/join_example.py`

**Preparation steps:**

- Collected 50 yearly FFA reasons and 68 external events.
- Stored all 118 clues in a separate context table.
- Stored average ticket prices in a separate yearly table.
- Documented source references and verification notes.
- Separated contextual events from the original ticket data.

**Known problems:**

- Multiple events may occur in the same year.
- Context must be aggregated before a yearly join.
- Temporal connections do not necessarily prove causality.
- Some fields are intentionally empty.

**Data dictionary:** [Combined Data Dictionary](docs/data_dictionary.md)

**Detailed documentation:** [Timeline README](docs/sources/timeline/README.md)

## Data Validation

The project currently contains 40 reported validation rules across its cleaning scripts and Wikipedia notebook.

| Dataset | Validation rules |
|---|---:|
| Q1 – FFA Cinema Key Figures | 8 |
| Q2 – FFA Cinema Visitors | 6 |
| Q3 – FFA Cinema Tickets | 6 |
| Q6 – Destatis Population | 9 |
| Q9 – Wikipedia Top Films | 11 |
| **Subtotal** | **40** |
| Timeline – Context Data | 14 |
| **Total** | **54** |

The timeline validation script contains 14 additional rules to detect inconsistencies and potential data entry errors in the manually compiled context dataset.

Validation includes checks for unique years, missing values, expected columns, complete time periods, plausible numerical values and consistency between related variables.

## Combined dataset

[`data/processed/combined_dataset.csv`](data/processed/combined_dataset.csv): Q3 (tickets), Q6 (population), the FFA ticket price and the timeline joined on `year`. 25 rows × 12 columns, 2001–2025, one row per year, match rate 25 of 25 years. Rebuild: `python scripts/combined_dataset.py`. Details and match rate: [`notebooks/combined/`](notebooks/combined/README.md).

## Plan

| Until | Step | Milestone |
|---|---|---|
| 13.11.2026 | Topic, sources, licences and research questions | Milestone 1: Roadmap |
| end of November | Explore and clean the base datasets → `data/processed/` | |
| 18.12.2026 | Combine the data by year, first pipeline, documentation | Milestone 2: Dataset |
| January 2027 | Analysis, visualisations, notebook | |
| 22.01.2027, 23:59 | Last commit | Repository deadline |
| 25.01.2027 | Presentation with running notebook | Milestone 3: Presentation |

## Team

| Name | GitHub |
|---|---|
| Ülkü Arslan | @ulkuarsl |
| Hafssa Zainou | @hafssazainou |
| Aqsa Shaikh | @ashaikhh |
| Chaymae Loukili | @chaymaeloukili |

## Repository structure

| Folder | Content |
|---|---|
| `docs/sources/` | All checked sources with licences and limitations |
| `docs/meetings/` | Meeting notes and task distribution |
| `data/raw/` | Original data (never changed) |
| `data/processed/` | Cleaned and combined data |
| `scripts/`, `notebooks/` | Code for cleaning and analysis |
| `tests/` | Automatic tests for the data rules (run with `python -m pytest -v`) |
| `.github/` | Pull request template and GitHub Actions (`workflows/checks.yml` runs the pipeline and the tests on every pull request) |
| `team/` | Personal work folders |

## Use of AI

We document every use of AI tools in [AI_USAGE.md](AI_USAGE.md).
Who did what is listed in [CONTRIBUTIONS.md](CONTRIBUTIONS.md).

## How to get the data

The raw datasets are stored in `data/raw/` to ensure reproducibility and transparency.

The FFA granted permission to use, combine and publish its numerical data with proper source attribution on 27 October 2026.

Original FFA publications (PDFs, PowerPoint files and film photographs) are not included in this repository.

The FFA reports are available from [ffa.de](https://www.ffa.de/broschueren.html), and the population data comes from [GENESIS-Online](https://genesis.destatis.de) (table 12411-0001).

See [FFA permission](docs/sources/ffa_permission.md) and [Source Overview](docs/sources/README.md) for permissions, download dates and further details.
The Wikipedia page "List of highest-grossing films in Germany" is stored in `data/raw/wikipedia/`. The Q9 dataset can be reproduced by running `notebooks/q9_wikipedia_films/q9_scrape.ipynb` using the saved HTML file.

## Team rules

- Nobody pushes to `main`. Every change comes as a pull request on its own branch.
- A teammate reviews every pull request before it is merged.
- We write commit messages that say what changed and why.
- Every branch starts from an issue and is named `feature/<issue number>-<topic>`, e.g. `feature/5-branch-naming`. The pull request closes the issue with `Closes #<number>`.
