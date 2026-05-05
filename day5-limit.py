products = [
    {"id": 1, "name": "apple", "price": 120, "qty": 3},
    {"id": 2, "name": "banana", "price": 80, "qty": 5},
    {"id": 3, "name": "orange", "price": 150, "qty": 2}
]

# price の高い順に並べ替え
sorted_products = sorted(products, key=lambda x: x["price"])

# 上位1件だけ取り出す
bottom1 = sorted_products[:1]

print(bottom1)
