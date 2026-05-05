products = [
    {"name": "Apple", "stock": 5},
    {"name": "Banana", "stock": 12},
    {"name": "Orange", "stock": 3},
    {"name": "Grape", "stock": 20}
]
total = 0

for p in products:
    total += p["stock"]

print("合計在庫数:", total)

sorted_products = sorted(products, key=lambda p: p["stock"])

print("在庫の少ない順:")
for p in sorted_products:
    print(p["name"], p["stock"])



def alert_low_stock(product):
    if product["stock"] < 5:
        print(product["name"], "の在庫が少ないです")
    else:
        print(product["name"], "は在庫十分です")

for p in products:
    alert_low_stock(p)

