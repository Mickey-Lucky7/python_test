import csv

# --- sales.csv を読む ---
rows = []
with open("sales.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

# --- product.csv を読む ---
products = []
with open("product.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        products.append(row)

print(products)



# --- product_dict を作る ---
product_dict = {}
for p in products:
    product_dict[p["id"]] = p

print(product_dict)

# --- JOIN 結果を表示 ---
print("JOIN 結果:")
for s in rows:
    pid = s["id"]
    p = product_dict[pid]
    print(s["id"], p["name"], p["category"], s["qty"], s["price"])

# --- JOIN 結果を CSV に書き出す ---
with open("joined_sales.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "name", "category", "qty", "price"])

    for s in rows:
        pid = s["id"]
        p = product_dict[pid]

        writer.writerow([
            s["id"],
            p["name"],
            p["category"],
            s["qty"],
            s["price"]
        ])

print("joined_sales.csv を作成しました")
with open("joined_sales.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "name", "category", "qty", "price", "subtotal"])

    for s in rows:
        pid = s["id"]
        p = product_dict[pid]

        subtotal = int(s["price"]) * int(s["qty"])

        writer.writerow([
            s["id"],
            p["name"],
            p["category"],
            s["qty"],
            s["price"],
            subtotal
        ])

print("joined_sales.csv を作成しました（subtotal 追加）")
