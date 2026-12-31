# World Café · Team Kino-Projekt · 18.12.2026

## Who sat where

| Member | Round 1 | Round 2 | Round 3 |
|---|---|---|---|
| Ülkü | | | |
| Chaymae | D · Integration | E · The dataset | A · Sources and licences |
| Aqsa | B · Web scraping | C · Cleaning and validation | D · Integration |
| Hafssa | | | |

## Table A · Sources and licences

### Feedback we got
- 

### Ideas from other teams
- 

## Table B · Web scraping

### Feedback we got
- We explained our scraper: `robots.txt` checked (our page allowed, a forbidden test path blocked), one request with our own User-Agent, the page saved in the repo, two parsers (BeautifulSoup and `pandas.read_html`) and 11 rules. 
- Question at the table: why scrape at all? Our FFA data say how many tickets were sold, but not which films. Letterboxd was not allowed, so we scraped the Wikipedia list (CC BY-SA) and join it via `year`.
- Question at the table: licence vs. `robots.txt`. `robots.txt` says what a program may load, the licence says what we may do with the data. We checked both. 

### Ideas from other teams
- Most groups scraped, because the project asked for it or because data were missing. Only 2 groups did not scrape. 
- Groups followed `robots.txt` and kept the server load low with pauses (`time.sleep`, sometimes with random wait times).
- Two groups scraped sites that do not allow it (IMDb, ImmoScout24), but do not publish the data. They wrote to the site owners and got no answer. We chose another source instead (Wikipedia instead of Letterboxd).
- Eurostat and OECD projects: use the official download or API, send only a few requests and wait up to 60 seconds for an answer. 
- Error handling: retry up to 3 times with longer pauses each time, and write clear error messages, for example "No concert table found. Has the page changed?".
- Stop the scraper when the number of tables changes, or when no title, no matching table or no records are found. This is like our rule "exactly 30 films". 
- Tool from another group: Crawl4AI.
- Data can get old quickly. For a small table on an official page, `pandas.read_html` is quick to write and easy to update. 


## Table C

### Feedback we got
- 

### Ideas from other teams
- 

## Table D · Integration

### Feedback we got
- We explained our key: `year`. It is unique in every source (checked with `assert`), and `validate="one_to_one"` stops the join if a year appears twice.
- All 25 years matched in every join (now 5 joins: Q3, Q6, price, timeline, Q9).
- Q1 (only 2021–2025) and Q2 (from 2003) have gaps. If we add them, it has to be a left join, so that no year is lost.
- What we had to align: tickets in millions vs. population in persons, population on 31 December, census breaks in 2011 and 2022.
- Note from the table: if a key has several rows (for example several clues for the same year), they must be aggregated first. We did this with the timeline (one row per year).

### Ideas from other teams
- Music project: build a full grid of all keys first (months × artists), then join every source to it. Use `many_to_one` when one value is valid for many rows (one price index per month for all artists).
- Music project: bring index values to the same base year (2017 = 100) before comparing them.
- Music project and bike project: show a match-rate table or the rows that did not match before the final export. We already do this in `combined_dataset.py`.
- Regional data project: check that names and codes are the same in all sources (for example country names vs. country codes).
- Bike project: numbers stored as text must be converted to numbers before joining.
- Film project: an ID that exists in many sources (IMDb ID) makes joining easy. For us, `year` plays this role.

## Table E · The dataset

### Feedback we got
- One row of our dataset is one year in Germany, 2001–2025: 25 rows and 14 columns (tickets, population, tickets per person, price, FFA reason, number of clues, top films).
- All sources are public. We should name the licence of every source clearly in the README.
- General comment for all groups: the README should be in English so that everyone can use the dataset. Ours already is.

### Ideas from other teams
- Culture project: publish the dataset on Zenodo to get a DOI, so others can cite it.
- Several groups: explain in the README how to recreate and extend the dataset, including the code and the licence limits.
- Bike project: check `robots.txt` before scraping a website.
- Rent project: some sources have no clear licence. This shows why it is important to check licences early.
- Film project: wants to predict how popular foreign and US films will be in Germany.
- Our own observation: most datasets at the table only describe the past. A forecast is a useful next step that was missing in most projects. We added one: a forecast of cinema visits for 2026.

## Harvest

### Patterns
- 

### Solutions
- 

### Open questions
- 

## Next steps

- [ ] 