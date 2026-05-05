products = [
    {"name": "apple", "price": 120, "qty": 3},
    {"name": "banana", "price": 80, "qty": 5},
    {"name": "orange", "price": 150, "qty": 2}
]

sorted_products = sorted(products, key=lambda x: x["price"], reverse=True)

total = 0

for item in sorted_products:
    subtotal = item["price"] * item["qty"]
    total = total + subtotal
print("合計:", total)


