import csv
import glob

# フォルダ内の CSV を全部取得
files = glob.glob("*.csv")

for file in files:
    with open(file, encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)
        print(file, "→", len(rows), "行")

