# Data Dictionary

Cinema Visits in Germany (2001–2025)
DIS 3.3 Data Integration – TH Köln

This document describes the cleaned datasets used in the project.
The common integration key is `year`.

## Dataset Overview

| Source | Period | Rows | Columns | Granularity |
|---|---|---:|---:|---|
| Q1 – FFA Cinema Key Figures | 2021–2025 | 5 | 8 | One row per year |
| Q2 – FFA Cinema Visitors | 2003–2025 | 23 | 24 | One row per year |
| Q3 – FFA Cinema Tickets | 2001–2025 | 25 | 2 | One row per year |
| Q6 – Destatis Population | 2001–2025 | 25 | 2 | One row per year |
| Q9 – Wikipedia Top Films | 2001–2025 | 25 | 4 | One row per year |
| Timeline Context | 2001–2025 | 118 | 12 | One row per clue |
| FFA Ticket Prices | 2001–2025 | 25 | 3 | One row per year |
| Combined dataset | 2001–2025 | 25 | 14 | One row per year |

## Combined Data Dictionary

| Source | Column | Data Type | Unit | Meaning |
|---|---|---|---|---|
| Q1 | year | int64 | Year | Calendar year |
| Q1 | population_ffa | int64 | Persons | Population reported by FFA |
| Q1 | tickets | int64 | Tickets | Number of cinema tickets sold |
| Q1 | revenue_eur | int64 | EUR | Total cinema box office revenue |
| Q1 | avg_ticket_price_eur | float64 | EUR | Average cinema ticket price |
| Q1 | screens | int64 | Screens | Number of cinema screens |
| Q1 | source_id | object | – | Source identifier |
| Q1 | source | object | – | Original source reference |
| Q2 | year | int | Year | Calendar year |
| Q2 | cinema_million_eur | int | Million EUR | Spending on cinema tickets |
| Q2 | dvd_bluray_vhs_million_eur | int | Million EUR | Spending on physical home video |
| Q2 | est_tvod_million_eur | float | Million EUR | Spending on digital film purchases and rentals |
| Q2 | svod_million_eur | float | Million EUR | Spending on streaming subscriptions |
| Q2 | total_million_eur | int | Million EUR | Total cinema and home video spending |
| Q2 | cinema_visitors_million | float | Million people | People who visited the cinema at least once |
| Q2 | cinema_reach_percent | float | % | Share of the surveyed population visiting cinemas |
| Q2 | visits_per_person | float | Visits | Average visits per cinema visitor |
| Q2 | home_video_users_million | float | Million people | Number of home video users |
| Q2 | home_video_reach_percent | float | % | Share of the surveyed population using home video |
| Q2 | cinema_or_home_video_users_million | float | Million people | People using cinema or home video |
| Q2 | cinema_or_home_video_reach_percent | float | % | Share using cinema or home video |
| Q2 | reach_survey_population | text | – | Survey population definition |
| Q2 | male_percent | float | % of tickets | Tickets bought by men |
| Q2 | female_percent | float | % of tickets | Tickets bought by women |
| Q2 | age_10_19_percent | float | % of tickets | Tickets bought by people aged 10–19 |
| Q2 | age_20_29_percent | float | % of tickets | Tickets bought by people aged 20–29 |
| Q2 | age_30_39_percent | float | % of tickets | Tickets bought by people aged 30–39 |
| Q2 | age_40_49_percent | float | % of tickets | Tickets bought by people aged 40–49 |
| Q2 | age_50_59_percent | float | % of tickets | Tickets bought by people aged 50–59 |
| Q2 | age_60_plus_percent | float | % of tickets | Tickets bought by people aged 60+ |
| Q2 | tickets_panel_million | float | Million tickets | Estimated tickets from the FFA panel survey |
| Q2 | avg_age | float | Years | Average age of cinema visitors |
| Q3 | year | int | Year | Calendar year |
| Q3 | tickets_total_million | float | Million tickets | Official number of cinema tickets sold |
| Q6 | year | int | Year | Calendar year |
| Q6 | population | int | Persons | German population on 31 December |
| Q9 | year | int | Year | Release year |
| Q9 | top_films_released | int | Films | Number of all-time top 30 films released in this year |
| Q9 | alltime_admissions_of_top_films | int | Admissions | All-time admissions assigned to the release year |
| Q9 | top_films_titles | text | – | Film titles separated by semicolons |
| Timeline | year | int | Year | Calendar year |
| Timeline | metric | text | – | Metric affected by the clue |
| Timeline | entry_type | text | – | Yearly reason or external event |
| Timeline | date | text | – | Date, period or year |
| Timeline | scope | text | – | Geographical or industry scope |
| Timeline | description | text | – | Description of the reason or event |
| Timeline | source_type | text | – | FFA, external or mixed source |
| Timeline | link_type | text | – | Strength of the connection |
| Timeline | link_note | text | – | Explanation of the connection |
| Timeline | citation | text | – | FFA citation and permission |
| Timeline | source_urls | text | – | References to original sources |
| Timeline | note | text | – | Verification notes and additional information |
| Price | year | int | Year | Calendar year |
| Price | price_eur_ffa | float | EUR | Average cinema ticket price |
| Price | price_ffa_source | text | – | Original FFA source reference |

## Data Quality and Cleaning

### Q1 – FFA Cinema Key Figures

- Original dataset: 5 rows and 15 columns.
- Cleaned dataset: 5 rows and 8 columns.
- Missing values: 0.
- Duplicate rows and years: 0.
- Removed rows: 0.
- Removed columns: 7.
- Validation rules: 8.
- All validation rules passed.
- Duplicate year detection tested successfully.

Detailed documentation:
[q1_data_dictionary.md](q1_data_dictionary.md)

### Q2 – FFA Cinema Visitors

- Cleaned dataset: 23 rows and 24 columns.
- Removed rows: 0.
- Removed metadata columns: `source_id` and `source`.
- Renamed `tickets_base_million` to `tickets_panel_million`.
- Added `reach_survey_population`.
- Missing historical values were preserved.
- EST/TVOD data is available from 2007.
- SVOD and reach data are available from 2015.
- Age and gender data are available from 2021.
- Validation rules: 6.

### Q3 – FFA Cinema Tickets

- Cleaned dataset: 25 rows and 2 columns.
- Missing values: 0.
- Four unnecessary columns removed.
- Validation rules: 6.
- All validation rules passed.

### Q6 – Destatis Population

- Raw period: 1950–2025.
- Filtered period: 2001–2025.
- Cleaned dataset: 25 rows and 2 columns.
- Removed years outside the research period.
- Converted dates into integer calendar years.
- Renamed `population_raw` to `population`.
- Removed unnecessary date and status columns.
 - Nine assert validation rules:
  - Expected column names.
  - Exactly 25 yearly records.
  - Unique years.
  - Complete period from 2001 to 2025.
  - No missing population values.
  - Integer population values.
  - Population between 75 and 90 million.
  - Annual population changes below 3%.
  - Correct population value for 2025.
- Cleaning logs document the number of rows after each preparation step.
- The validation requires zero missing values.

### Q9 – Wikipedia Top Films

- Original list: 30 films.
- Removed 18 films released before 2001.
- Remaining films: 12.
- Aggregated by release year.
- Cleaned dataset: 25 rows and 4 columns.
- Validation rules: 11.
- Years without top films contain zero films
  and zero admissions.
- Empty film titles are intentional.

### Timeline Context

- 118 rows and 12 columns.
- 50 yearly FFA reasons and 68 external events.
- Multiple rows per year are possible.
- Some fields are intentionally empty.
- Reasons and events must be aggregated or filtered
  before joining to a yearly dataset.
- External events provide context and do not necessarily
  explain changes in cinema attendance.

### FFA Ticket Prices

- 25 yearly records covering 2001–2025.
- Three columns.
- Average ticket prices are stored in EUR.
- The original source is documented for each year.

## Validation Overview

| Source | Assert Rules |
|---|---:|
| Q1 | 8 |
| Q2 | 6 |
| Q3 | 6 |
| Q6 | 9 |
| Q9 | 11 |
| Total reported rules | 40 |

The total includes 29 rules in the cleaning scripts
and 11 rules in the Wikipedia notebook.
Timeline-specific validation rules are not included.

## Known Limitations

- FFA figures may be rounded.
- The definition of cinemas changed in 2025.
- Q2 survey coverage changed in 2019.
- Q2 age and gender percentages refer to ticket shares,
  not absolute numbers of individual visitors.
- Age group percentages may sum to 99–101% due to rounding.
- Destatis census corrections cause breaks in 2011 and 2022.
- FFA and Destatis population figures must not be mixed.
- Q9 contains only the all-time top 30 films.
- Q9 admissions refer to all-time admissions, not
  annual cinema attendance.
- Timeline events do not prove causal relationships.

## Integration Rules

- Use `year` as the common integration key.
- Preserve missing values unless a replacement is justified.
- Check compatible units before joining datasets.
- Q1 ticket numbers are absolute counts.
- Q3 ticket numbers are in millions.
- Q2 panel ticket estimates are not official ticket counts.
- Use Q6 population for per-capita calculations.
- Aggregate the timeline before a one-to-one yearly join.

## Sources

See [Sources and Licences](sources/README.md)
and [Timeline Documentation](sources/timeline/README.md).

## Combined dataset (`combined_dataset.csv`)

25 rows × 14 columns, 2001–2025, one row per year. Created by `scripts/combined_dataset.py`.

| Column | Data type | Unit | Description | Source |
|---|---|---|---|---|
| year | int64 | Year | Calendar year; join key | all |
| tickets_total_million | float64 | Million tickets | Cinema tickets sold in Germany | Q3 |
| population | int64 | Persons | Population of Germany on 31 December | Q6 |
| tickets_per_capita | float64 | Tickets per person | `tickets_total_million × 1,000,000 / population`, rounded to 3 decimals | Q3 + Q6 |
| price_eur_ffa | float64 | EUR | Average cinema ticket price according to the FFA | price_ffa.csv |
| price_ffa_source | object | – | Booklet and page of the price | price_ffa.csv |
| ffa_reason | object | – | The FFA explanation for the change in tickets that year | timeline |
| ffa_reason_type | object | – | How the reason is linked: `stated_by_source`, `observation`, … | timeline |
| ffa_citation | object | – | FFA permission and citation (booklet, page) | timeline |
| ffa_note | object | – | How the reason was checked, own calculations | timeline |
| n_clues | int64 | Count | Number of clues for the ticket change that year (without `background` rows) | timeline |
| n_stated_by_source | int64 | Count | Clues where a source names the reason itself | timeline |
| top_films_released | int64 | Count | Number of films from the German all-time top 30 released in this year. 0 = no such film that year (a real value, not missing) | Q9 |
| top_films_titles | object | – | Titles of these films, separated by "; ". Empty = no top film that year | Q9 |