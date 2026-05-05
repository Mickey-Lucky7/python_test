import csv

# ① 分類ロジック（Day3 で作った形）
def match(row):
    return (
        "システム" in row["title"]
        or "障害" in row["title"]
        or "メンテナンス" in row["title"]
        or "アップデート" in row["title"]
        or "リリース" in row["title"]
    )



# ② CSV を読み込んで分類
with open("news_scraped.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:import csv

# 分類ロジック
def match(row):
    return (
        "速報" in row["title"]
        or "発表" in row["title"]
        or "会見" in row["title"]
    )


# 抽出結果を書き込む CSV を準備
with open("news_filtered.csv", "w", encoding="utf-8", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["date", "title"])  # ヘッダー

    # 元データを読み込む
    with open("news_scraped.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if match(row):
                writer.writerow([row["date"], row["title"]])
