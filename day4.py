import csv
import requests
from bs4 import BeautifulSoup

url = "https://news.yahoo.co.jp/"
res = requests.get(url)
soup = BeautifulSoup(res.text, "html.parser")

# 記事ブロック（2026年4月時点）
items = soup.select("li.sc-dRFtgE")

with open("news_scraped.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["title", "link", "date"])

    for item in items[:10]:
        a = item.select_one("a")
        title_tag = item.select_one("h3")
        date_tag = item.select_one("time")

        if a and title_tag and date_tag:
            title = title_tag.get_text()
            link = a.get("href")
            date = date_tag.get_text()
            writer.writerow([title, link, date])

