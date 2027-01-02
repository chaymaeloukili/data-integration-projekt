
# Q2 – FFA, Kinobesucher*innen 2025

Spending on cinema and home video, cinema reach, and who goes to the cinema (age and gender) in Germany, 2003–2025.

## Source

- Publisher: FFA (Filmförderungsanstalt, German Federal Film Board)
- Publication: [Kinobesucher*innen 2025 (PDF)](https://www.ffa.de/files/dokumentenverwaltung/studien%20mafo%20%28bearbeitet%20HS%29/2026/FFA_Kinobesucher_innen_2025.pdf), pages 12, 16, 58, 59 and 60
- Method: panel survey (YouGov Shopper, about 20,000 people aged 10+), values are extrapolated
- Licence: use and publication with permission from the FFA, with source ([permission](../../docs/sources/ffa_permission.md))
- How to cite: Source: Filmförderungsanstalt (FFA), Kinobesucher*innen 2025

## Data

| | File | Content |
|---|---|---|
| Raw | `data/raw/ffa/ffa_spending_cinema_homevideo_2003_2025.csv` | Spending on cinema, DVD/Blu-ray, EST/TVOD and SVOD, 23 rows |
| Raw | `data/raw/ffa/ffa_visitors_reach_2015_2025.csv` | Cinema and home video users and reach, 11 rows |
| Raw | `data/raw/ffa/ffa_visitors_age_gender_2021_2025.csv` | Share of tickets by age group and gender, 5 rows |
| Raw | `data/raw/ffa/ffa_cinema_svod_subscribers_2025.csv` | Cinema use of SVOD subscribers vs. population, 2025 only, 2 rows |
| Clean | `data/processed/q2_ffa_visitors_clean.csv` | Files 1–3 joined by `year`, 23 rows (2003–2025) × 24 columns |

Data dictionary: [`docs/data_dictionary.md`](../../docs/data_dictionary.md)

## Used for

- Sub-question 2: Is streaming replacing cinemas? Spending on cinema and streaming 2003–2025
- Sub-question 3: Who is returning to cinemas? Age groups 2021–2025 (with ticket prices from Q1)

## Steps

| Step | File | What I did | Status |
|---|---|---|---|
| 1 | `q2_explore.ipynb` | Looked at all 4 raw files: columns, data types, missing values, sum checks (total, gender, age groups), method change in 2019; checked suspicious values against the PDF | done |
| 2 | `q2_clean.ipynb` | Dropped `source_id` and `source`, renamed `tickets_base_million` to `tickets_panel_million`, marked the 2019 survey change, joined files 1–3 by `year` | done |
| 2 | [`scripts/q2_clean.py`](../../scripts/q2_clean.py) | Same cleaning steps as a script. Run from the main folder: `python scripts/q2_clean.py` | done |
| 3 | [`scripts/q2_clean.py`](../../scripts/q2_clean.py) | Added 6 validation rules (assert) and a cleaning log (rows after each step: 23 → 5 → 11 → 23, no row lost or duplicated) | done |
| 3 | `q2_clean.ipynb` | Broke two rules on purpose on a copy of the data (duplicate year, gender not 100): both rules stop with the right message | done |
| 4 | `uf2_cinema_vs_streaming.ipynb` | Sub-question 2: mean spending on cinema and streaming per period (`groupby`), one sentence with a number, chart `uf2_cinema_vs_streaming.png`| done |

## Known issues

- Values are estimates from a panel survey, not official counts. For ticket numbers use Q3, not `tickets_panel_million`.
- Many values were collected later: EST/TVOD from 2007, SVOD and reach from 2015, age and gender from 2021. Earlier years are left empty, not 0.
- From 2019 the survey covers all people living in Germany, before only German citizens. For comparisons across 2019, use the percentage columns.
- The age groups add up to 99–101 % because of rounding.
- Some values are identical in 2016/2017 and 2020/2021. Both are confirmed in the PDF (p. 16), so they are not copy errors.
- File 4 (SVOD subscribers) is not joined, because its rows are groups, not years. It is used as a single fact for sub-question 2.