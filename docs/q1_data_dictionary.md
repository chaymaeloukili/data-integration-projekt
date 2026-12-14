# Data Dictionary – Q1 FFA Cinema Key Figures

Source: Filmförderungsanstalt (FFA), Das Kinojahr 2025
Period: 2021–2025
Dataset shape: 5 rows × 8 columns
Granularity: One row per year

| Column | Data Type | Unit | Description |
|---|---|---|---|
| year | int64 | Year | Calendar year |
| population_ffa | int64 | Persons | Population reported by FFA |
| tickets | int64 | Tickets | Number of cinema tickets sold |
| revenue_eur | int64 | EUR | Total cinema box office revenue |
| avg_ticket_price_eur | float64 | EUR | Average cinema ticket price |
| screens | int64 | Screens | Number of cinema screens |
| source_id | object | – | Identifier of the data source |
| source | object | – | Original source reference |

## Data Quality

- Missing values: 0
- Duplicate rows: 0
- Duplicate years: 0
- Negative values: 0
- Removed rows: 0
- Removed columns: 7
- Validation rules: 8
- All validation rules passed.

## Known Limitations

- The dataset only covers the period from 2021 to 2025.
- Average ticket prices are rounded.
- The population values are based on the FFA source.