# Q6 – Destatis, Population of Germany (12411-0001)

Population of Germany on 31 December of each year, 2001–2025. Needed to calculate cinema tickets per person.

## Source

- Publisher: Statistisches Bundesamt (Destatis, Federal Statistical Office)
- Table: [12411-0001 "Bevölkerung: Deutschland, Stichtag"](https://genesis.destatis.de/datenbank/online/statistic/12411/table/12411-0001), GENESIS-Online, downloaded on 22.10.2026 ([details](../../data/raw/destatis/README.md))
- Licence: [Data licence Germany – Attribution – Version 2.0 (dl-de/by-2-0)](https://www.govdata.de/dl-de/by-2-0)
- How to cite: © Statistisches Bundesamt (Destatis), 2026
- Data dictionary: [`docs/q6_data_dictionary.md`](../../docs/q6_data_dictionary.md)

## Data

| | File | Content |
|---|---|---|
| Raw | `data/raw/destatis/12411-0001_de.csv` | 89 lines: 6 title lines, one row per year 1950–2025 (76 rows: date, population, status flag), 7 lines of footnotes |
| Clean | `data/processed/q6_destatis_population.csv` | `year`, `population`, 25 rows (2001–2025) |

## Used for

- Sub-question 1: cinema attendance per person and breaks in the trend (with Q3 tickets)
- Sub-question 5: cinema attendance per person before and after the launch of Netflix and Amazon Prime Video (2014)

## Steps

| Step | File | What I did | Status |
|---|---|---|---|
| 1 | `01_explore.ipynb` | Looked at the raw file as text (title lines, footnotes, separator, encoding), read only the data rows with pandas, checked data types, missing values and placeholders (none), the status flag (`e` in all 76 rows), missing years (none, 1950–2025 complete) and the range 2001–2025 (80.3 to 83.6 million). Drew a line chart and listed the biggest changes from one year to the next | done |
| 2 | `02_clean.ipynb` | Read only the data rows, turned the date 31.12.yyyy into `year`, kept 2001–2025 and the columns `year` and `population`, checked 4 rules (25 rows, unique years, no missing values, 2025 matches the raw file), saved the clean table | done |
| 2 | [`scripts/q6_clean.py`](../../scripts/q6_clean.py) | Same cleaning steps as a script. Run from the main folder: `python scripts/q6_clean.py` | done |
| 3 | [`scripts/q6_clean.py`](../../scripts/q6_clean.py) | Added a cleaning log (89 lines → 76 data rows → 25 years) and 9 validation rules (assert): expected columns, 25 years, year unique, years 2001–2025 complete, no missing values, whole persons, range 75–90 million, change from one year to the next below 3 %, check value for 2025. The script stops if a rule fails ([PR #37](https://github.com/chaymaeloukili/data-integration-projekt/pull/37)) | done |
| 3 | `02_clean.ipynb` | Broke one rule on purpose: a copy with the year 2025 twice is stopped with "expected 25 years" ([PR #37](https://github.com/chaymaeloukili/data-integration-projekt/pull/37)) | done |

## Known issues

- Values from 2011 onwards are based on the 2011 census, values from 2022 onwards on the 2022 census. This causes breaks in the series: 2010 → 2011 −1,423,702 persons (−1.7 %), a statistical correction, not an actual decline. The values were not changed; comparisons across 2011 should be made with care.
- The biggest increase in 2001–2025 is 2015 (+978,147 persons). The footnotes of the table do not explain it.
- The population refers to 31 December, not to the annual average, so tickets per person are slightly imprecise.
- All values have the Destatis status flag `e` (final value), so the column `value_status` was dropped.
- Before 1990 the table covers only the former West Germany; this does not affect 2001–2025.
- Q1 has its own population (`population_ffa`, 2021–2025), which differs from Q6 in 2022 and 2023. We use Q6 as the only population source.
