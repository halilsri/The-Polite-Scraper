import requests
import os
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time

current_url = "https://books.toscrape.com/catalogue/"
link_list = []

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