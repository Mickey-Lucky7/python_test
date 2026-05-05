products = [
    {"id": 1, "name": "apple", "price": 120, "qty": 3},
    {"id": 2, "name": "banana", "price": 80, "qty": 5},
    {"id": 3, "name": "orange", "price": 150, "qty": 2}
]

# price の高い順に並べ替え
sorted_products = sorted(products, key=lambda x: x["price"], reverse=True)

# 上位2件だけ取り出す
top2 = sorted_products[:2]

print(top2)
