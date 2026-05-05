products = [
    {"name": "apple", "price": 120, "qty": 3},
    {"name": "banana", "price": 80, "qty": 5},
    {"name": "orange", "price": 150, "qty": 2}
]
total = 0

max_name = ""
max_value = 0

for item in products:
    if item["price"] >= 100:
        print(item["name"], item["price"])




