# Data Quality Report

This report summarises the structure and missing values of all CSV files in `data/processed/`.

Missing values are reported but not automatically changed.

## Dataset Overview

| Dataset | Rows | Columns | Missing values | Years |
|---|---:|---:|---:|---|
| combined_dataset.csv | 25 | 12 | 0 | 2001–2025 |
| price_ffa.csv | 25 | 3 | 0 | 2001–2025 |
| q1_ffa_kinojahr_key_figures_2021_2025_clean.csv | 5 | 8 | 0 | 2021–2025 |
| q2_ffa_visitors_clean.csv | 23 | 24 | 292 | 2003–2025 |
| q3_ffa_tickets.csv | 25 | 2 | 0 | 2001–2025 |
| q6_destatis_population.csv | 25 | 2 | 0 | 2001–2025 |
| q9_wikipedia_top_films_clean.csv | 25 | 4 | 17 | 2001–2025 |
| timeline_context.csv | 118 | 12 | 231 | 2001–2025 |

## combined_dataset.csv

| Column | Data type | Missing values |
|---|---|---:|
| year | int64 | 0 |
| tickets_total_million | float64 | 0 |
| population | int64 | 0 |
| tickets_per_capita | float64 | 0 |
| price_eur_ffa | float64 | 0 |
| price_ffa_source | object | 0 |
| ffa_reason | object | 0 |
| ffa_reason_type | object | 0 |
| ffa_citation | object | 0 |
| ffa_note | object | 0 |
| n_clues | int64 | 0 |
| n_stated_by_source | int64 | 0 |

## price_ffa.csv

| Column | Data type | Missing values |
|---|---|---:|
| year | int64 | 0 |
| price_eur_ffa | float64 | 0 |
| price_ffa_source | object | 0 |

## q1_ffa_kinojahr_key_figures_2021_2025_clean.csv

| Column | Data type | Missing values |
|---|---|---:|
| year | int64 | 0 |
| population_ffa | int64 | 0 |
| tickets | int64 | 0 |
| revenue_eur | int64 | 0 |
| avg_ticket_price_eur | float64 | 0 |
| screens | int64 | 0 |
| source_id | object | 0 |
| source | object | 0 |

## q2_ffa_visitors_clean.csv

| Column | Data type | Missing values |
|---|---|---:|
| year | int64 | 0 |
| cinema_million_eur | int64 | 0 |
| dvd_bluray_vhs_million_eur | int64 | 0 |
| est_tvod_million_eur | float64 | 4 |
| svod_million_eur | float64 | 12 |
| total_million_eur | int64 | 0 |
| cinema_visitors_million | float64 | 12 |
| cinema_reach_percent | float64 | 12 |
| visits_per_person | float64 | 12 |
| home_video_users_million | float64 | 12 |
| home_video_reach_percent | float64 | 12 |
| cinema_or_home_video_users_million | float64 | 12 |
| cinema_or_home_video_reach_percent | float64 | 12 |
| reach_survey_population | object | 12 |
| male_percent | float64 | 18 |
| female_percent | float64 | 18 |
| age_10_19_percent | float64 | 18 |
| age_20_29_percent | float64 | 18 |
| age_30_39_percent | float64 | 18 |
| age_40_49_percent | float64 | 18 |
| age_50_59_percent | float64 | 18 |
| age_60_plus_percent | float64 | 18 |
| tickets_panel_million | float64 | 18 |
| avg_age | float64 | 18 |

## q3_ffa_tickets.csv

| Column | Data type | Missing values |
|---|---|---:|
| year | int64 | 0 |
| tickets_total_million | float64 | 0 |

## q6_destatis_population.csv

| Column | Data type | Missing values |
|---|---|---:|
| year | int64 | 0 |
| population | int64 | 0 |

## q9_wikipedia_top_films_clean.csv

| Column | Data type | Missing values |
|---|---|---:|
| year | int64 | 0 |
| top_films_released | int64 | 0 |
| alltime_admissions_of_top_films | int64 | 0 |
| top_films_titles | object | 17 |

## timeline_context.csv

| Column | Data type | Missing values |
|---|---|---:|
| year | int64 | 0 |
| metric | object | 0 |
| entry_type | object | 0 |
| date | object | 0 |
| scope | object | 0 |
| description | object | 0 |
| source_type | object | 0 |
| link_type | object | 0 |
| link_note | object | 95 |
| citation | object | 68 |
| source_urls | object | 0 |
| note | object | 68 |
