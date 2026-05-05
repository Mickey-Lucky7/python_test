def hello():
    print("こんにちは、美紀さん！")

hello()
hello()
hello()
hello()
hello()
hello()

fruits = ["apple", "banana", "orange"]

for f in fruits:
    print(f)

person = {"name": "Miki", "age": 20}

print(person["name"])
print(person["age"])

import csv

with open("sample.csv", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

import csv

with open("sample.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["name"]
        price = row["price"]
        print(f"{name} の価格は {price} 円です")


total = 0
for row in reader:
    total += int(row["price"])
print("合計:", total)

max_item = None
max_price = 0

for row in reader:
    price = int(row["price"])
    if price > max_price:
        max_price = price
        max_item = row["name"]

print("最も高い商品:", max_item, max_price)
