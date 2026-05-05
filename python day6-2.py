sales = [
    {"name": "apple", "price": 120, "qty": 3},
    {"name": "banana", "price": 80, "qty": 5},
    {"name": "orange", "price": 150, "qty": 2}
]

total = 0

for item in sales:
    subtotal = item["price"] * item["qty"]
    if subtotal >= 300:
        total = total + subtotal

print(total)

