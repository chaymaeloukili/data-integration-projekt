# Q1 – FFA, Das Kinojahr 2025

Annual key figures of the German cinema market from 2021 to 2025, including ticket sales, revenue, population, average ticket prices and cinema screens.

## Source

- Publisher: FFA (Filmförderungsanstalt, German Federal Film Board)
- Publication: [Das Kinojahr 2025](https://www.ffa.de/broschueren.html)
- Licence: Use and publication with permission from the FFA, with source attribution ([permission](../../docs/sources/ffa_permission.md))
- How to cite: Source: Filmförderungsanstalt (FFA), Das Kinojahr 2025

## Data

| | File | Content |
|---|---|---|
| Raw | `data/raw/ffa/ffa_kinojahr_key_figures_2021_2025.csv` | 5 rows, 15 columns, 2021–2025 |
| Clean | `data/processed/q1_ffa_kinojahr_key_figures_2021_2025_clean.csv` | 5 rows, 8 columns, 2021–2025 |

One row represents one calendar year.

## Used for

- Sub-question 3: Changes in cinema audiences and average ticket prices after the COVID-19 pandemic.
- Combined with Q2 using `year` as the common key.

## Steps

| Step | File | What I did | Status |
|---|---|---|---|
| 1 | `q1_exploration.py` | Explored the raw dataset, checked missing values, duplicates, data types and numerical consistency | Done |
| 2 | [`scripts/q1_clean.py`](../../scripts/q1_clean.py) | Removed 7 unnecessary columns while preserving all 5 rows | Done |
| 3 | [`scripts/q1_clean.py`](../../scripts/q1_clean.py) | Added 8 validation rules and checked the cleaned dataset ([PR #28](https://github.com/chaymaeloukili/data-integration-projekt/pull/28)) | Done |
| 4 | `q1_validation_test.ipynb` | Intentionally introduced a duplicate year to demonstrate that validation detects incorrect data | Done |
| 5 | `q1_validation_test.ipynb` | Moved the notebook into the Q1 folder and removed the redundant cleaning script ([PR #33](https://github.com/chaymaeloukili/data-integration-projekt/pull/33)) | Done |
| 6 | [`docs/q1_data_dictionary.md`](../../docs/q1_data_dictionary.md) | Documented column names, data types, units and limitations | Done |
| 7 | [`uf3_age_ticket_prices.ipynb`](../combined/uf3_age_ticket_prices.ipynb) | Combined Q1 and Q2, analysed age groups and ticket prices, and created visualisations ([PR #43](https://github.com/chaymaeloukili/data-integration-projekt/pull/43)) | Awaiting merge |

## Validation

The cleaning script contains eight assert validation rules:

1. Years must be unique.
2. The dataset must contain exactly five rows.
3. All years from 2021 to 2025 must be present.
4. No missing values are allowed.
5. No duplicate rows are allowed.
6. Ticket sales must be positive.
7. Average ticket prices must be positive.
8. Calculated and reported average ticket prices must differ by no more than EUR 0.02.

The script stops if a validation rule fails.

### Data quality results

| Check | Result |
|---|---:|
| Rows before cleaning | 5 |
| Rows after cleaning | 5 |
| Columns before cleaning | 15 |
| Columns after cleaning | 8 |
| Removed rows | 0 |
| Removed columns | 7 |
| Missing values | 0 |
| Duplicate rows | 0 |
| Validation rules passed | 8/8 |

## How to run

Run the following command from the repository root:

    python scripts/q1_clean.py

The cleaned dataset is saved in `data/processed/`.

The validation test can be reproduced by running `q1_validation_test.ipynb`.

## Known issues

- The dataset only covers the period from 2021 to 2025.
- Average ticket prices are rounded, which can cause small differences between calculated and reported values.
- Population figures are based on the FFA source.
- Cinema attendance in 2021 was still affected by the COVID-19 pandemic.
- The dataset does not provide a pre-pandemic baseline for UF3.

## Documentation

- [Q1 Data Dictionary](../../docs/q1_data_dictionary.md)
- [Combined Data Dictionary](../../docs/data_dictionary.md)
- [Source Overview](../../docs/sources/README.md)
