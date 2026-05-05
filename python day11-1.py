import csv

def filter_and_sort(input_file, output_file, filter_key, filter_value, sort_key, reverse=False):
    with open(input_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # ① フィルタ（WHERE）
    filtered = [row for row in rows if row[filter_key] == filter_value]

    # ② 並び替え（ORDER BY）
    sorted_rows = sorted(filtered, key=lambda x: int(x[sort_key]), reverse=reverse)

    # ③ 書き出し
    with open(output_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(reader.fieldnames)
        for row in sorted_rows:
            writer.writerow([row[h] for h in reader.fieldnames])

    print("完了:", output_file)


# 実行
filter_and_sort(
    "merged_sales.csv",
    "fruit_sorted.csv",
    "category",
    "fruit",
    "price",
    reverse=True
)
