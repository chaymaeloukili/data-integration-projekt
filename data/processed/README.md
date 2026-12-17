# Processed data

Cleaned data, created from `data/raw/` with the scripts in [`scripts/`](../../scripts/README.md) and the notebooks in [`notebooks/`](../../notebooks/README.md). Files in `data/raw/` are never changed. Every file has one or more rows per year in the column `year`.

| File | Rows × columns | Years | Created by | Data dictionary |
|---|---|---|---|---|
| `q1_ffa_kinojahr_key_figures_2021_2025_clean.csv` | 5 × 8 | 2021–2025 | `scripts/q1_clean.py` | [q1](../../docs/q1_data_dictionary.md) |
| `q2_ffa_visitors_clean.csv` | 23 × 24 | 2003–2025 | `scripts/q2_clean.py` | [all sources](../../docs/data_dictionary.md) |
| `q3_ffa_tickets.csv` | 25 × 2 | 2001–2025 | `scripts/q3_clean.py` | [all sources](../../docs/data_dictionary.md) |
| `q6_destatis_population.csv` | 25 × 2 | 2001–2025 | `scripts/q6_clean.py` | [q6](../../docs/q6_data_dictionary.md) |
| `q9_wikipedia_top_films_clean.csv` | 25 × 4 | 2001–2025 | `notebooks/q9_wikipedia_films/q9_scrape.ipynb` | [all sources](../../docs/data_dictionary.md) |
| `timeline_context.csv` | 118 × 12 | 2001–2025 | collected by hand from the FFA booklets and other sources, checked by `scripts/timeline_check.py` | [timeline](../../docs/timeline_data_dictionary.md) |
| `price_ffa.csv` | 25 × 3 | 2001–2025 | collected by hand from the FFA booklets, checked by `scripts/timeline_check.py` | [timeline](../../docs/timeline_data_dictionary.md) |
| `combined_dataset.csv` | 25 × 14 | 2001–2025 | `scripts/combined_dataset.py`, shown step by step in `notebooks/combined/combined_dataset.ipynb` | [all sources](../../docs/data_dictionary.md) |

`combined_dataset.csv` is the combined dataset: Q3, Q6, the FFA price, the timeline and Q9 (top films per year) joined on `year`, one row per year. Q1 and Q2 are not joined yet (shorter periods), this is decided after the World Café.` Details: [`notebooks/combined/`](../../notebooks/combined/README.md).