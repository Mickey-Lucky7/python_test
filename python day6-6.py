import csv

rows = []

with open("sales.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)
       
print(rows)

total = 0

for r in rows:
    subtotal = int(r["price"]) * int(r["qty"])
    total += subtotal

print("合計売上:", total)

category_total = {}

for r in rows:
    cat = r["category"]
    subtotal = int(r["price"]) * int(r["qty"])

    if cat not in category_total:
        category_total[cat] = 0

    category_total[cat] += subtotal

print("カテゴリ別売上:", category_total)

print("数量が3以上の商品:")

for r in rows:
    if int(r["qty"]) >= 3:
        print(r["name"], r["qty"])

print("売上の多い順:")

sorted_rows = sorted(
    rows,
    key=lambda r: int(r["price"]) * int(r["qty"]),
    reverse=True
)

for r in sorted_rows:
    subtotal = int(r["price"]) * int(r["qty"])
    print(r["name"], subtotal)

print("売上トップ3:")

top3 = sorted_rows[:3]

for r in top3:
    subtotal = int(r["price"]) * int(r["qty"])
    print(r["name"], subtotal)

import csv

with open("top3.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "subtotal"])  # ヘッダー

    for r in top3:
        subtotal = int(r["price"]) * int(r["qty"])
        writer.writerow([r["name"], subtotal])

print("top3.csv を作成しました")

import csv

with open("new_sales.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "name", "price", "qty", "category"])  # ヘッダー

    for r in rows:
        if int(r["qty"]) >= 3:
            writer.writerow([
                r["id"],
                r["name"],
                r["price"],
                r["qty"],
                r["category"]
            ])

print("new_sales.csv を作成しました")
