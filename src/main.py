import requests
import os

url = 'https://books.toscrape.com/catalogue/page-1.html'
headers = {'user-agent':'FlyRankInternshipA9/1.0 (+https://github.com/halilsri/The-Polite-Scraper)'}

r = requests.get(url, headers=headers, timeout=5)
if r.status_code == 200:
    if os.path.exists("cache/"):
        if os.path.exists("cache/catalogue-page-1.html"):
            with open("cache/catalogue-page-1.html", "r") as f:
                response = f.read()
            print(f"CACHE HIT - Size: {len(r.content)} bytes")
        else:
            with open("cache/catalogue-page-1.html", "x") as f:
                f.write(str(r.text))
            print(f"FETCH - Size: {len(r.content)} bytes")
    else:
        os.mkdir("cache")
        with open("cache/catalogue-page-1.html", "x") as f:
            f.write(str(r.text))
        print(f"FETCH - Size: {len(r.content)} bytes")

else:
    print("Error")

