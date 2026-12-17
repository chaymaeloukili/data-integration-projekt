# Wikipedia data (Q9)

Raw data scraped from the English Wikipedia page "List of highest-grossing films in Germany".
The files are saved as downloaded and are not changed. Cleaned data: `data/processed/q9_wikipedia_top_films_clean.csv`.

| File | Content |
|---|---|
| `highest_grossing_films_germany.html` | The full page, saved on 2026-12-12 (one request). Kept in Git so the exact state of the page is saved, even if Wikipedia changes it later (team decision of 2026-12-13). |
| `highest_grossing_films_germany_admissions.csv` | The table "Most successful films by admissions" extracted from the page: 30 rows × 4 columns (`Rank`, `Title`, `Year`, `Admissions[1]`), column names as on the page |

- URL: https://en.wikipedia.org/wiki/List_of_highest-grossing_films_in_Germany
- Downloaded: 2026-12-12, 16:24, by Aqsa Shaikh, User-Agent `DIS33-cinema-project/1.0 (TH Koeln student project)`
- robots.txt: allowed for this page, no crawl delay (checked on 2026-12-12)
- Licence: [CC BY-SA](https://en.wikipedia.org/wiki/Wikipedia:Text_of_the_Creative_Commons_Attribution-ShareAlike_4.0_International_License) (attribution required, scraped data shared under the same licence)
- How it was made: [`notebooks/q9_wikipedia_films/q9_scrape.ipynb`](../../../notebooks/q9_wikipedia_films/q9_scrape.ipynb)
- Source check: [`docs/sources/q9_wikipedia_films.md`](../../../docs/sources/q9_wikipedia_films.md)
- How to cite: Wikipedia contributors, "List of highest-grossing films in Germany", Wikipedia, retrieved 2026-12-12, CC BY-SA

## Important notes

- The list only has the 30 most successful films of all time, so most years have no top film.
- A film counts all its admissions, also from later years. A film released in December mostly counts for the next year.