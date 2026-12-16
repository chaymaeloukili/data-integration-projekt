# Q9 – Wikipedia, List of highest-grossing films in Germany

Scraped source: the 30 most successful films in Germany by admissions, summarised per release year, 2001–2025.

## Source

- Publisher: Wikipedia contributors
- Page: [List of highest-grossing films in Germany](https://en.wikipedia.org/wiki/List_of_highest-grossing_films_in_Germany), table 0 ("Most successful films by admissions")
- Scraped: 2026-12-12, 16:24 (one request, page saved in the repo)
- Licence: CC BY-SA (attribution required, scraped data shared under the same licence)
- Source check (robots.txt, terms, technique): [`docs/sources/q9_wikipedia_films.md`](../../docs/sources/q9_wikipedia_films.md)
- How to cite: Wikipedia contributors, "List of highest-grossing films in Germany", Wikipedia, retrieved 2026-12-12, CC BY-SA

## Why we scrape it

- Our FFA data show **how many** tickets were sold, but not **which films** were big hits. This list adds that context for the timeline.
- It is our web scraping part: open data from Destatis plus data we collected ourselves.
- It is context, not an explanation: admissions are counted over all years (see Known issues).

## Data

| | File | Content |
|---|---|---|
| Raw | `data/raw/wikipedia/highest_grossing_films_germany.html` | The downloaded page, unchanged (state of 2026-12-12) |
| Raw | `data/raw/wikipedia/highest_grossing_films_germany_admissions.csv` | The scraped table, unchanged, 30 rows × 4 columns |
| Clean | `data/processed/q9_wikipedia_top_films_clean.csv` | `year`, `top_films_released`, `alltime_admissions_of_top_films`, `top_films_titles`, 25 rows (2001–2025) |

Data dictionary: [`docs/data_dictionary.md`](../../docs/data_dictionary.md)

## Used for

- Context for the timeline: in which years big hits were released
- Sub-question 4: which films are particularly successful in Germany

## Steps

All steps are in `q9_scrape.ipynb`. Run it from top to bottom: it reads the saved page and sends no new request to Wikipedia.

| Step | What I did | Status |
|---|---|---|
| 1 | Inspected the page with DevTools: 5 tables with class `wikitable`, static HTML | done |
| 2 | Checked `robots.txt` in Python: our page allowed, a forbidden test path blocked, no crawl delay | done |
| 3 | Downloaded the page once with our User-Agent and saved it (cache) | done |
| 4 | Parsed table 0 with BeautifulSoup, saved it unchanged | done |
| 5 | Checks: same result with a second parser (`pandas.read_html`), 3 random rows compared with the page | done |
| 6 | Cleaning: kept 2001–2025 (30 → 12 films), converted rank, year and admissions to numbers, renamed columns | done |
| 7 | Summarised per release year (25 rows); years without a top film get 0 | done |
| – | 11 validation rules (assert) in total | done |

## Known issues

- Admissions are counted over all years and assigned to the release year. A film released in December mostly counts for the next year (e.g. Avatar, 2009: most admissions in 2010).
- Only the 30 most successful films of all time: most years have no top film, and successful recent films (e.g. "Das Kanu des Manitu", 2025) are missing.
- So the table shows in which years big hits were released, not ticket sales per year. For admissions per year, the FFA top 10 in "Das Kinojahr" are more precise.
- The list is maintained by volunteers and may change. We keep the page from 2026-12-12 in the repo.
