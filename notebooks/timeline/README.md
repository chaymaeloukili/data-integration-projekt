# Timeline – checks

Checks the timeline files: the reasons and events that can explain the ups and downs of cinema tickets (and the ticket price) in Germany, 2001–2025.

The timeline itself (sources, columns, join rules) is described in [`docs/sources/timeline/`](../../docs/sources/timeline/README.md).

## Files

| File | What it does |
|---|---|
| `timeline_checks.ipynb` | Runs the validation rules on both timeline files and shows that a rule can fail |

## Data

| File (`data/processed/`) | Rows × columns | Content |
|---|---|---|
| `timeline_context.csv` | 118 × 12 | One row per clue: the FFA reason per year and metric (50 rows) and external events (68 rows) |
| `price_ffa.csv` | 25 × 3 | FFA average ticket price per year and its source |

Data dictionary: [`docs/timeline_data_dictionary.md`](../../docs/timeline_data_dictionary.md)

## Validation

14 rules in [`scripts/timeline_check.py`](../../scripts/timeline_check.py), for example: all 25 years, only allowed values, no missing values in required columns, no duplicate rows, exactly one FFA reason per year and metric, every FFA reason has a citation, ticket price between 5 and 12 EUR.

The notebook adds one FFA reason a second time to a copy of the data. The rule "exactly one yearly_reason per year and metric" stops it, so the rules do not just pass on every input.

## How to run

From the main folder of the repository:

    python scripts/timeline_check.py

Or open `timeline_checks.ipynb` and run all cells.

## Sources and licence

- Numbers and reasons: Filmförderungsanstalt (FFA), Das Kinojahr 2001–2025, used with permission of the FFA ([permission](../../docs/sources/ffa_permission.md))
- Events: press, authorities and other websites; every row lists its URLs