# Data Dictionary – Timeline (context and FFA price)

Source: Filmförderungsanstalt (FFA), Das Kinojahr 2001–2025 (FFA permission of 2026-10-27), plus external sources (press, authorities, other websites) for events; every row lists its URLs
Period: 2001–2025
Files: `data/processed/timeline_context.csv`, `data/processed/price_ffa.csv`
Details and join rules: `docs/sources/timeline/README.md`

## timeline_context.csv

Dataset shape: 118 rows × 12 columns
Granularity: One row per clue (reason or event). A year can have several rows (1:n). Per year and metric there is exactly one `yearly_reason` row.

| Column | Data Type | Unit | Description |
|---|---|---|---|
| year | int64 | Year | Calendar year the clue relates to; join key |
| metric | object | – | `tickets_million` or `price_eur`: which change the clue relates to |
| entry_type | object | – | `yearly_reason` (FFA explanation for this year and metric) or `event` |
| date | object | – | Date, period or year as text (formats differ, e.g. `2014-09-16`, `2006-06/07`, `2003-summer`) |
| scope | object | – | Germany, International, Europe, Film industry |
| description | object | – | The reason or event; FFA wording in German in parentheses with English translation |
| source_type | object | – | `ffa`, `external` or `mixed` |
| link_type | object | – | Strength of the link to tickets or price: `stated_by_source`, `observation`, `hypothesis`, `background`, `none` |
| link_note | object | – | Short remark on the link type (optional) |
| citation | object | – | FFA permission and citation with booklet and page (only `yearly_reason`) |
| source_urls | object | – | One or more URLs, separated by ` ; ` |
| note | object | – | How the row was checked, own calculations (only `yearly_reason`) |

## price_ffa.csv

Dataset shape: 25 rows × 3 columns
Granularity: One row per year

| Column | Data Type | Unit | Description |
|---|---|---|---|
| year | int64 | Year | Calendar year; join key |
| price_eur_ffa | float64 | EUR | Average cinema ticket price according to the FFA |
| price_ffa_source | object | – | Booklet and page of the value |

## Data Quality

- Missing values: 0 in all required columns. Empty by design: `link_note` (95 rows), `citation` and `note` (68 rows each, all `event` rows)
- Duplicate rows: 0
- Years covered: 25 of 25 (2001–2025) in both files
- Rows: 50 `yearly_reason` (25 tickets + 25 price), 68 `event`
- link_type: 36 stated_by_source, 31 observation, 42 hypothesis, 7 background, 2 none
- Removed rows: 0 (all 50 FFA reasons and 68 events from the first version are kept)
- Validation rules: 14 in `scripts/timeline_check.py` (columns, all 25 years, allowed values for metric, entry_type, source_type and link_type, no missing values in required columns, no duplicate rows, exactly one yearly_reason per year and metric, citation for every yearly_reason; price: columns, 25 years, no missing values, range 5–12 EUR)
- All validation rules passed. `notebooks/timeline/timeline_checks.ipynb` shows that a rule fails when one FFA reason is added twice.
- All FFA numbers and quotations were checked against the booklets; verbatim quotations are in `verification_log.md`.

## Known Limitations

- Only rows with `link_type == "stated_by_source"` are reasons; all other rows are context or leads, not explanations.
- External rows are not checked against the FFA booklets; their facts come from the linked sources.
- "Own calculations" (share of German films in a change) are rough: distributor reports and official ticket counts have different bases.
- `date` is text, not a date type; in two rows `year` differs from `date` because the event is assigned to the year it affects (e.g. the 2023 Hollywood strikes under 2024).
- 2007 price: the FFA corrected its value later (6.12 → 6.04 EUR); we use 6.04.
- 2001 and 2002 price: no reason was searched for (`link_type == "none"`).