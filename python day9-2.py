import csv
import glob

def merge_sales(pattern, output_file):
    files = glob.glob(pattern)
    merged_rows = []

    for file in files:
        with open(file, encoding="utf-8") as f:
            reader = csv.reader(f)
            rows = list(reader)

            # 1行目（ヘッダー）は最初のファイルだけ採用
            if not merged_rows:
                merged_rows.append(rows[0])

            # 2行目以降を追加
            merged_rows.extend(rows[1:])

    # 結果を書き出す
    with open(output_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(merged_rows)

    print("完了:", output_file, "に書き出しました")

# 実行
merge_sales("sales*.csv", "merged_sales.csv")
