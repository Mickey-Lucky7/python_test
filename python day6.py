sales = [
    {"name": "apple", "price": 120, "qty": 3},
    {"name": "banana", "price": 80, "qty": 5},
    {"name": "orange", "price": 150, "qty": 2}
]

result = []

for item in sales:
    if item["price"] * item["qty"] > 300:
        print(item["name"])



print(result)
