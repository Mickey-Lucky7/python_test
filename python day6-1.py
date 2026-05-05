sales = [
    {"name": "apple", "price": 120, "qty": 3},
    {"name": "banana", "price": 80, "qty": 5},
    {"name": "orange", "price": 150, "qty": 2}
]

total = 0

for item in sales:
    # 小計を計算して total に足す
    # ここを書きなさい
    total = total + item["price"] * item["qty"]

print(total)

