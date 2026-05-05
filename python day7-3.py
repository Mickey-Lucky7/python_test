import csv

counts = {}

with open("product.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cat = row["category"]
        if cat not in counts:
            counts[cat] = 0
        counts[cat] += 1

sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
for cat, num in sorted_counts:
    print(cat, num)



print(counts)

