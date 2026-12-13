# Source check: Wikipedia, List of highest-grossing films in Germany

## Why we scrape Wikipedia

Our FFA and Destatis data show **how many** tickets were sold each year, but not **why**. Big hits are one possible explanation for strong years (e.g. 2009 or 2015).

The Wikipedia page "List of highest-grossing films in Germany" ranks the most successful films in Germany by admissions and gives the release year of each film. We join it to our yearly data via `year` and check whether years with many top films coincide with peaks in ticket sales.

It is a **supporting source for the timeline**: it adds context, but it does not replace the official FFA figures.

- **Licence:** CC BY-SA (attribution required, share-alike for the scraped data)
- **Limitation:** the list counts all admissions of a film, also from later years. A film released in December mostly counts for the next year. The list only contains the 30 most successful films of all time, so successful recent films that are not in this list (e.g. "Das Kanu des Manitu", 2025) count as 0.

## Checklist (Lab 05, Task 7)

1. **Source:** https://en.wikipedia.org/wiki/List_of_highest-grossing_films_in_Germany – we need the film title, release year and admissions.
2. **Data ladder:** no direct download of this table. Wikipedia offers an API, but for one page a single request is enough.
3. **robots.txt:** allowed for our page (`can_fetch` = True, test with `/w/index.php` = False), no Crawl-delay set. Checked on 2026-12-12.
4. **Terms of use:** text under CC BY-SA. No login, no paywall, no CAPTCHA.
5. **Personal data:** none (films and numbers only).
6. **Technique:** static HTML (the tables are in the page source). Tool: requests + BeautifulSoup.
7. **Effort:** 1 request, a few seconds.
8. **Verdict:** scrape it (one polite request, cached).

## Origin of the data

- **URL:** https://en.wikipedia.org/wiki/List_of_highest-grossing_films_in_Germany
- **Downloaded:** 2026-12-12, 16:24 (one request, cached in `data/raw/wikipedia/highest_grossing_films_germany.html`)
- **User-Agent:** DIS33-cinema-project/1.0 (TH Koeln student project)
- **robots.txt:** allowed for our page, no Crawl-delay (checked on 2026-12-12)
- **Licence:** CC BY-SA
- **Raw HTML in the repo:** team decision of 2026-12-13. We keep the downloaded page in Git, so that the exact state of the page from 2026-12-12 is saved, even if Wikipedia changes it later.