# Data Dictionary – Q6 Destatis Population

Source: Statistisches Bundesamt (Destatis), GENESIS-Online, table [12411-0001](https://genesis.destatis.de/datenbank/online/statistic/12411/table/12411-0001) "Bevölkerung: Deutschland, Stichtag", licence [dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0), downloaded on 22.10.2026
Period: 2001–2025
Dataset shape: 25 rows × 2 columns
Granularity: One row per year

| Column | Data Type | Unit | Description |
|---|---|---|---|
| year | int64 | Year | Calendar year; the value refers to 31 December of that year |
| population | int64 | Persons | Population of Germany on 31 December |

## Data Quality

- Missing values: 0
- Duplicate rows: 0
- Duplicate years: 0
- Negative values: 0
- Removed rows: 51 (years 1950–2000; the raw file has 76 years), plus title and footer lines
- Removed columns: 2 (`date_raw`, turned into `year`; `value_status`, Destatis status flag, `e` = final value for all years)
- Validation rules: 9
- All validation rules passed.

## Known Limitations

- Values from 2011 onwards are based on the 2011 census, values from 2022 onwards on the 2022 census. This causes breaks in the series (2010 → 2011: −1.7 %). The values were not changed.
- The population refers to 31 December, not to the annual average, so tickets per person are slightly imprecise.
- Before 1990 the table covers only the former West Germany; this does not affect 2001–2025.