# Q3 – FFA, Vom Film zum Kinoerlebnis (2026)

Main time series of the project: cinema tickets in Germany per year, 2001–2025.

## Source

- Publisher: FFA (Filmförderungsanstalt, German Federal Film Board)
- Publication: [Vom Film zum Kinoerlebnis (PDF)](https://www.ffa.de/files/dokumentenverwaltung/studien%20mafo/2026/Vom_Film_zum_Kinoerlebnis_Zahlen-Daten-Fakten_FKM_2026.pdf), slides 9 and 13
- Licence: use and publication with permission from the FFA, with source ([permission](../../docs/sources/ffa_permission.md))
- How to cite: Source: Filmförderungsanstalt (FFA), Vom Film zum Kinoerlebnis (2026)

## Data

| | File | Content |
|---|---|---|
| Raw | `data/raw/ffa/ffa_tickets_total_arthouse_2001_2025.csv` | Tickets in all cinemas and in arthouse cinemas, 6 columns |
| Clean | `data/processed/q3_ffa_tickets.csv` | `year`, `tickets_total_million`, 25 rows (2001–2025) |

## Used for

- Sub-question 1: cinema attendance per person and breaks in the trend (with Q6 population)
- Sub-question 5: cinema attendance before and after the launch of Netflix and Amazon Prime Video (2014)

## Steps

| Step | File | What I did | Status |
|---|---|---|---|
| 1 | `01_explore.ipynb` | Looked at the raw data: columns, years, values; wrote first observations and questions for the analysis | done |
| 2 | `02_clean.ipynb` | Removed 4 columns that are not needed, checked for missing values, saved the clean table | done |
| 2 | [`scripts/q3_clean.py`](../../scripts/q3_clean.py) | Same cleaning steps as a script | done |
| 3 | [`scripts/q3_clean.py`](../../scripts/q3_clean.py) | Added validation rules (assert) before saving. The script stops if a rule fails ([PR #23](https://github.com/chaymaeloukili/data-integration-projekt/pull/23)) | done |
| 4 | [`scripts/q3_clean.py`](../../scripts/q3_clean.py), `02_clean.ipynb` | Added a cleaning log with the number of rows after every step, a 7th rule that compares two columns, and a test in the notebook that shows a rule can fail ([PR #41](https://github.com/chaymaeloukili/data-integration-projekt/pull/41)) | done |
| 5 | `03_uf1_tickets_per_person.ipynb` | Sub-question 1: joined Q3 and Q6 on `year` and calculated tickets per person, with a chart ([PR #39](https://github.com/chaymaeloukili/data-integration-projekt/pull/39)) | done |
| 6 | `03_uf1_tickets_per_person.ipynb` | Hypothesis test: 2014–2019 vs. 2022–2025 with the Mann-Whitney U test and effect size, Welch t-test for comparison, and a sensitivity check with two trend periods (2001–2013 and 2001–2019) (issue #77) | in review |

## Validation

7 rules, checked with `assert` in `scripts/q3_clean.py`:

1. Arthouse tickets are not higher than all tickets (compares two columns, checked before the arthouse column is removed)
2. 25 years
3. Every year appears only once
4. All years from 2001 to 2025 are there
5. No missing ticket values
6. All ticket values are positive
7. Only the columns `year` and `tickets_total_million`

Cleaning log: 25 rows after every step (load, remove 4 columns, validation, save). No rows were removed.

## How to run

From the main folder of the repository:

    python scripts/q3_clean.py

## Known issues

- Values are taken from chart labels in the PDF, so they are rounded to 0.1 million.
- 2020 and 2021: cinemas were closed for months because of COVID-19.
- The arthouse columns were removed, because the FFA changed its definition of arthouse cinemas in 2009.
- For tickets per person (with Q6): the population has breaks because of the censuses in 2011 and 2022.

## Later

- `data/raw/ffa/ffa_german_market_share_2001_2025.csv` (market share of German films) will be cleaned later, so it can be combined with Letterboxd.
