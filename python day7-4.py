import csv

totals = {}

with open("sales.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cat = row["category"]
        subtotal = int(row["price"]) * int(row["qty"])

        if cat not in totals:
            totals[cat] = 0
        totals[cat] += subtotal
for cat, total in totals.items():
    print(cat, total)

