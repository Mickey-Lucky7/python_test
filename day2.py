import csv

# 1回目：表示
with open("sample.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["name"]
        price = int(row["price"])
        print(f"{name} の価格は {price} 円です")

# 2回目：合計
with open("sample.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    total = 0
    for row in reader:
        total += int(row["price"])
    print("合計:", total)

# 3回目：最大値
with open("sample.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    max_item = None
    max_price = 0
    for row in reader:
        price = int(row["price"])
        if price > max_price:
            max_price = price
            max_item = row["name"]
    print("最も高い商品:", max_item, max_price)

    import csv

with open("sample.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["name"]
        price = row["price"]
    
        print(f"{name} | {price} |")

        import csv

items = []

with open("sample.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        items.append({
            "name": row["name"],
            "price": int(row["price"])
        })

# 価格の高い順に並び替え
sorted_items = sorted(items, key=lambda x: x["price"], reverse=True)

for item in sorted_items:
    print(f"{item['name']} | {item['price']} 円")


import csv

items = []

with open("sample.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        items.append({
            "name": row["name"],
            "price": int(row["price"])
        })

# 価格の高い順に並び替え
sorted_items = sorted(items, key=lambda x: x["price"], reverse=True)

for item in sorted_items:
    print(f"{item['name']} | {item['price']} 円")

for item in items:
    if item["price"] >= 100:
        print(item["name"], item["price"])

total = sum(item["price"] for item in items)
avg = total / len(items)
print("平均価格:", avg)


import csv

items = []

with open("sample.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        items.append({
            "name": row["name"],
            "price": int(row["price"])
        })

print("=== 商品レポート ===")

# 件数
print("件数:", len(items))

# 合計
total = sum(item["price"] for item in items)
print("合計金額:", total)

# 平均
avg = total / len(items)
print("平均価格:", avg)

# 最高値
max_item = max(items, key=lambda x: x["price"])
print("最高価格:", max_item["name"], max_item["price"])

# 最安値
min_item = min(items, key=lambda x: x["price"])
print("最安価格:", min_item["name"], min_item["price"])

# 並び替え（高い順）
print("\n--- 高い順 ---")
for item in sorted(items, key=lambda x: x["price"], reverse=True):
    print(item["name"], item["price"])

items = []

with open("sample.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        items.append({
            "name": row["name"],
            "price": int(row["price"])
        })

print("=== 商品レポート ===")

# 件数
print("件数:", len(items))