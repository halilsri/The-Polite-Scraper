## Target classification

* **Target Site:** Books to Scrape (`https://books.toscrape.com`)

* **Target Purpose & Appropriateness:** The site is explicitly built as a public practice sandbox for learning and testing web scraping. Scraping is permitted and encouraged by the platform for educational purposes.

* **Scope:** Restricted strictly to the first 3 catalogue pages, covering exactly 60 individual book detail pages.

* **Data to Collect:** Book Title, Product URL, Price Text, Availability, Rating, Description, Source Page, Fetch Time.

* **Robots.txt Analysis:** A request to `https://books.toscrape.com/robots.txt` returns a 404 (no robots file found). While a missing file is not an implicit permission on production sites, scraping this specific target is appropriate because the site is an explicitly declared practice sandbox.

* **Compliance Statement:** I will not reuse this code on another site without checking its rules and terms first.