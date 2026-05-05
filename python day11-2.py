import csv

def process_data(input_file, output_file, filter_key, filter_value, sort_key, reverse=False):
    # ① 読み込み
    with open(input_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # ② フィルタ
    filtered = [row for row in rows if row[filter_key] == filter_value]

    # ③ 並び替え
    sorted_rows = sorted(filtered, key=lambda x: int(x[sort_key]), reverse=reverse)

    # ④ 書き出し
    with open(output_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(reader.fieldnames)
        for row in sorted_rows:
            writer.writerow([row[h] for h in reader.fieldnames])

    print("完了:", output_file)
process_data(
    "merged_sales.csv",      # 入力ファイル
    "fruit_sorted2.csv",     # 出力ファイル
    "category",              # 絞り込みに使う列
    "fruit",                 # 絞り込みの値
    "price",                 # 並び替えに使う列
    reverse=True             # True なら降順（高い順）
)
