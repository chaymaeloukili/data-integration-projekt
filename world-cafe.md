# World Café · Team Kino-Projekt · 18.12.2026

## Who sat where

| Member | Round 1 | Round 2 | Round 3 |
|---|---|---|---|
| Ülkü | | | |
| Chaymae | | | |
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

## Table D

### Feedback we got
- 

### Ideas from other teams
- 

## Table E

### Feedback we got
- 

### Ideas from other teams
- 

## Harvest

### Patterns
- 

### Solutions
- 

### Open questions
- 

## Next steps

- [ ] 