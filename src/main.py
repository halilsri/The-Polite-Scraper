import requests
import os
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time
from datetime import datetime, timezone
import re
import json

current_url = "https://books.toscrape.com/catalogue/"
link_list = []
all_books = []
clean_records = []

for page_count in range(1,4):  
    os.makedirs("cache", exist_ok=True)
    if os.path.exists(f"cache/catalogue-page-{page_count}.html"):
        with open(f"cache/catalogue-page-{page_count}.html", "r", encoding="utf-8") as f:
            response = f.read()
            soup = BeautifulSoup(response, 'html.parser')
            for link in soup.find_all('article', class_="product_pod"):
                link_list.append(urljoin(current_url, link.find('h3').find('a').get('href')))
            next_li = soup.find("li", class_="next")
            next_link = next_li.find("a").get('href')
            new_url = urljoin(current_url, next_link)
            
    else:
        if page_count == 1:
            url = 'https://books.toscrape.com/catalogue/page-1.html'
            headers = {'user-agent':'FlyRankInternship-A9/1.0 (+https://github.com/halilsri/The-Polite-Scraper)'}
            r = requests.get(url, headers=headers, timeout=5)
            with open("cache/catalogue-page-1.html", "w", encoding="utf-8") as f:
                f.write(str(r.text))

            soup = BeautifulSoup(r.text, 'html.parser')

            for link in soup.find_all('article', class_="product_pod"):
                link_list.append(urljoin(current_url, link.find('h3').find('a').get('href')))

            next_li = soup.find("li", class_="next")
            next_link = next_li.find("a").get('href')
            new_url = urljoin(current_url, next_link)     

        else:
            time.sleep(0.5)
            r = requests.get(new_url, headers=headers, timeout=5)
            with open(f"cache/catalogue-page-{page_count}.html", "w", encoding="utf-8") as f:
                f.write(str(r.text))
            soup = BeautifulSoup(r.text, 'html.parser')
            for link in soup.find_all('article', class_="product_pod"):
                link_list.append(urljoin(current_url, link.find('h3').find('a').get('href')))

            next_li = soup.find("li", class_="next")
            next_link = next_li.find("a").get('href')
            new_url = urljoin(current_url, next_link) 

print(f"catalogue_pages={page_count} , discovered={len(link_list)} , unique_urls={len(link_list)}")

for raw_count in range(1, len(link_list) + 1):
    url = link_list[raw_count-1]
    headers = {'user-agent':'FlyRankInternship-A9/1.0 (+https://github.com/halilsri/The-Polite-Scraper)'}
   

    if os.path.exists(f"cache/book-{raw_count}.html"):
        with open(f"cache/book-{raw_count}.html", "r", encoding="utf-8") as f:
            response = f.read()

        new_dict = {}
        soup = BeautifulSoup(response, 'html.parser')
        desc = soup.find("div", id="product_description").find_next_sibling('p')
        new_dict.update({
            "title": soup.select_one("div.col-sm-6.product_main > h1").get_text(strip=True),
            "product_url": url,
            "price_text": soup.select_one("table > tr:nth-of-type(4) > td").get_text(strip=True),
            "availability_text": soup.select_one("table > tr:nth-of-type(6) > td").get_text(strip=True),
            "rating_text": soup.select_one("p.star-rating")['class'][1] if soup.select_one("p.star-rating")['class'][1] else None,
            "description": desc.get_text(strip=True) if desc else None,
            "source_page": 'https://books.toscrape.com/catalogue/page-1.html' if raw_count < 21 else 'https://books.toscrape.com/catalogue/page-2.html' if raw_count < 41 else 'https://books.toscrape.com/catalogue/page-3.html',
            "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        })
        all_books.append(new_dict)

    else:
        time.sleep(0.5)
        r = requests.get(url, headers=headers, timeout=5)
        with open(f"cache/book-{raw_count}.html", "w", encoding="utf-8") as f:
            f.write(str(r.text))
        new_dict = {}
        soup = BeautifulSoup(r.text, 'html.parser')
        desc = soup.find("div", id="product_description").find_next_sibling('p')
        new_dict.update({
            "title": soup.select_one("div.col-sm-6.product_main > h1").get_text(strip=True),
            "product_url": url,
            "price_text": soup.select_one("table > tr:nth-of-type(4) > td").get_text(strip=True),
            "availability_text": soup.select_one("table > tr:nth-of-type(6) > td").get_text(strip=True),
            "rating_text": soup.select_one("p.star-rating")['class'][1] if soup.select_one("p.star-rating")['class'][1] else None,
            "description": desc.get_text(strip=True) if desc else None,
            "source_page": 'https://books.toscrape.com/catalogue/page-1.html' if raw_count < 21 else 'https://books.toscrape.com/catalogue/page-2.html' if raw_count < 41 else 'https://books.toscrape.com/catalogue/page-3.html',
            "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        })
        all_books.append(new_dict)

print(f"details_pages ={len(all_books)}")
print(f"First raw record: {all_books[0]}")

errors = []

for book in all_books:
    try:
        title = book['title'].strip()
        price_gbp = float(book['price_text'].lstrip('Â£ ').strip())
        stock = int(re.findall(r"\d+", book['availability_text'])[0])
        description = book['description'].strip()
        str_to_number = {
            "One":1,
            "Two":2,
            "Three":3,
            "Four":4,
            "Five":5
        }
        numerical_ratings = str_to_number[book['rating_text']]
        new_dict = {}
        new_dict.update({
                "title": title,
                "product_url": book['product_url'],
                "price": price_gbp,
                "stock": stock,
                "rating": numerical_ratings,
                "description": description,
                "source_page": book['source_page'],
                "fetched_at": book['fetched_at']
            })
        clean_records.append(new_dict)
    except Exception as e:
        errors.append({
            "Error_type": type(e)
        })

with open("books.json", "w", encoding="utf-8") as f:
    json.dump(clean_records, f, indent=2)
with open("errors.json", "w", encoding="utf-8") as f:
    json.dump(errors, f, indent=2)