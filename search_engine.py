# search_engine.py
import requests
from bs4 import BeautifulSoup
import re

def web_search(query):
    search_url = f"https://www.bing.com/search?q={query.replace(' ', '+')}+in+English"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(search_url, headers=headers, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    links = []
    for item in soup.select("li.b_algo h2 a")[:3]:
        link = item.get("href")
        if link:
            links.append(link)

    contents = []
    for url in links:
        try:
            page = requests.get(url, headers=headers, timeout=10)
            page_soup = BeautifulSoup(page.text, "html.parser")

            paragraphs = page_soup.find_all("p")
            text = " ".join(p.get_text() for p in paragraphs[:5])

            text = re.sub(r'\s+', ' ', text)
            contents.append(text)

        except Exception:
            continue

    return contents
