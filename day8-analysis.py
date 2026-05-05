import csv

sales = []

with open("sales.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["price"] = int(row["price"] or 0)
        row["qty"] = int(row["qty"] or 0)
        sales.append(row)

# ここからDay8
for item in sales:
    item["total"] = item["price"] * item["qty"]

print(sales[0])

filtered = [item for item in sales if item["total"] >= 300]
print("▼抽出結果")
print(filtered)

sorted_sales = sorted(filtered, key=lambda x: x["total"], reverse=True)

print("▼並べ替え")
print(sorted_sales)

top2 = sorted_sales[:2]

print("▼上位2件")
print(top2)
print("▼見やすく表示")
for item in top2:
    print(item["name"], item["total"])
    # ⑦ 結果をCSVに書き出す（レポート化）
output_file = "result.csv"

# 書き出す項目のタイトル（ヘッダー）
fieldnames = ["name", "total"]

with open(output_file, mode="w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    
    # ヘッダーを書き込む
    writer.writeheader()
    
    # top2の内容を書き込む（不要なデータを除き、nameとtotalだけにする）
    for item in top2:
        writer.writerow({"name": item["name"], "total": item["total"]})

print(f"\n✅ 分析結果を {output_file} に保存しました！")