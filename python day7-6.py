import csv

# ① product.csv を辞書に読み込む
products = {}
with open("product.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        products[row["id"]] = row

# ② sales.csv を読み込みながら JOIN ＆ 小計計算
totals = {}
with open("sales.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        pid = row["id"]
        merged = {**row, **products[pid]}
        subtotal = int(merged["price"]) * int(merged["qty"])

        cat = merged["category"]
        if cat not in totals:
            totals[cat] = 0
        totals[cat] += subtotal

# ③ totals を売上の高い順に並び替える
sorted_totals = sorted(totals.items(), key=lambda x: x[1], reverse=True)

# ③ 結果を CSV に書き出す
with open("result.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["category", "total"])
    for cat, total in sorted_totals:   # ← ここが正しい
        writer.writerow([cat, total])
