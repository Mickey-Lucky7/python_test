products = [
    {"id": 1, "name": "apple", "price": 120, "qty": 3},
    {"id": 2, "name": "banana", "price": 80, "qty": 5},
    {"id": 3, "name": "orange", "price": 150, "qty": 2}
]

# price の高い順に並べ替え
sorted_products = sorted(products, key=lambda x: x["price"], reverse=True)

print(sorted_products)

