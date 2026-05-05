import csv
import glob

def merge_filter_sort(pattern, output_file, filter_key, filter_value, sort_key, reverse=False):
    files = glob.glob(pattern)
    merged = []

    # ① マージ
    for file in files:
        with open(file, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)

            if not merged:
                merged.append(reader.fieldnames)

            for row in rows:
                merged.append([row[h] for h in reader.fieldnames])

    # ② フィルタ
    filtered = [row for row in merged[1:] if row[reader.fieldnames.index(filter_key)] == filter_value]

    # ③ 並び替え
    idx = reader.fieldnames.index(sort_key)
    sorted_rows = sorted(filtered, key=lambda x: int(x[idx]), reverse=reverse)

    # ④ 書き出し
    with open(output_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(reader.fieldnames)
        writer.writerows(sorted_rows)

    print("完了:", output_file)

# 実行
merge_filter_sort(
    "sales*.csv",
    "fruit_final.csv",
    "category",
    "fruit",
    "price",
    reverse=True
)