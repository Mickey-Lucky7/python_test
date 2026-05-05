import csv

with open("news.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        datetime = row["datetime"]
        category = row["category"]
        title = row["title"]
        print(f"{datetime} | {category} | {title}")
import csv

with open("news.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["category"] == "重要":
            print(row["datetime"], row["category"], row["title"])
import csv

with open("news.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["category"] == "情報" and "システム" in row["title"]:
            print(row["datetime"], row["category"], row["title"])
import csv

with open("news.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:

        is_info = row["category"] == "情報"
        has_system = "システム" in row["title"]

        if is_info and has_system:
            print(row["datetime"], row["category"], row["title"])
import csv

keywords = ["システム", "案内"]

with open("news.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:

        # どれか1つでも含まれていれば True
        has_keyword = any(kw in row["title"] for kw in keywords)

        if row["category"] == "情報" and has_keyword:
            print(row["datetime"], row["category"], row["title"])
def match(row):
    return (
        row["category"] == "情報"
        and "システム" in row["title"]
    )

import csv

with open("news.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if match(row):
            print(row["datetime"], row["category"], row["title"])
import csv

keywords = ["システム", "案内"]

with open("news.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:

        has_keyword = any(kw in row["title"] for kw in keywords)

        if row["category"] == "情報" and has_keyword:
            print(row["datetime"], row["category"], row["title"])
import csv

def match(row):
    return (
        row["category"] == "情報"
        and ("システム" in row["title"] or "案内" in row["title"])
    )

with open("news.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if match(row):
            print(row["datetime"], row["category"], row["title"])
