import csv

# ① product.csv を辞書に読み込む
products = {}
with open("product.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        products[row["id"]] = row

# ② sales.csv を読み込みながら JOIN
with open("sales.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        pid = row["id"]
        merged = {**row, **products[pid]}
        print(merged)

