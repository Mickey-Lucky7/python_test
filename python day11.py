import csv

def sort_csv(input_file, output_file, key_name, reverse=False):
    with open(input_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # 並び替え（key_name の列でソート）
    rows_sorted = sorted(rows, key=lambda x: int(x[key_name]), reverse=reverse)

    # 書き出し
    with open(output_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(reader.fieldnames)
        for row in rows_sorted:
            writer.writerow([row[h] for h in reader.fieldnames])

    print("完了:", output_file)

# 実行
sort_csv("merged_sales.csv", "sorted_by_price.csv", "price", reverse=True)
