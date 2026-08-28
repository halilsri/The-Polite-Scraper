## Target classification

* **Target Site:** Books to Scrape (`https://books.toscrape.com`)

* **Target Purpose & Appropriateness:** The site is explicitly built as a public practice sandbox for learning and testing web scraping. Scraping is permitted and encouraged by the platform for educational purposes.

* **Scope:** Restricted strictly to the first 3 catalogue pages, covering exactly 60 individual book detail pages.

* **Data to Collect:** Book Title, Product URL, Price Text, Availability, Rating, Description, Source Page, Fetch Time.

* **Robots.txt Analysis:** A request to `https://books.toscrape.com/robots.txt` returns a 404 (no robots file found). While a missing file is not an implicit permission on production sites, scraping this specific target is appropriate because the site is an explicitly declared practice sandbox.

* **Compliance Statement:** I will not reuse this code on another site without checking its rules and terms first.

## Run the scraper (Run command)
```bash
python src/main.py
```

## Politeness & Pipeline Architecture

* **Honest User-Agent:** Every HTTP request sends an explicit header identifying the agent and repository: "FlyRankInternship-A9/1.0 (+https://github.com/halilsri/The-Polite-Scraper)"

* **Local File Caching:** Initial raw HTML responses are saved under cache/ (cache/catalogue-page-*.html, cache/book-*.html). Subsequent runs read directly from the local disk, preventing repeated network traffic during development.

* **Rate Limiting:** A delay of at least 500ms is enforced between outbound network calls.

* **Timeout:** Every request enforces a 5-second timeout limit to avoid blocking.

* **No Browser Needed:** All catalogue and book data is rendered on the server in static HTML.

## Sample Run Report
```json
{
  "Start_time": "2026-08-28T20:42:08.607329+00:00",
  "Duration": 78.841385,
  "Pages_fetched": 63,
  "Cache_hits": 0,
  "Valid_records": 60,
  "Invalid_records": 0,
  "Failed_pages": 0
}
```

## Ethics Note

* **APIs First:** Always use an official, documented API if one is provided by the service owner.

* **Boundaries:** Never bypass authentication mechanisms, paywalls, CAPTCHAs, or IP-based rate limiting.

* **Data Minimization:** Extract strictly what is required for the intended purpose, and respect server resources at all times.