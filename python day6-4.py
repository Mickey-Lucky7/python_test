import csv

total = 0

with open("sales.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["category"] == "fruit":
            # price と qty を整数に変換
            # subtotal を計算
            subtotal = int(row["price"]) * int(row["qty"])
            # total に足す
            total = total + subtotal

print(total)
