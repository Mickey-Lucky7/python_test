import csv
import glob

def count_rows(pattern):
    files = glob.glob(pattern)
    for file in files:
        with open(file, encoding="utf-8") as f:
            reader = csv.reader(f)
            rows = list(reader)
            print(file, "→", len(rows), "行")

# ① すべての CSV
count_rows("*.csv")

# ② sales だけ
count_rows("sales*.csv")

# ③ product だけ
count_rows("product*.csv")
