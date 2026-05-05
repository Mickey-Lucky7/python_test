import csv
import glob

def merge_sales(pattern, output_file):
    files = glob.glob(pattern)
    merged = []

    for file in files:
        with open(file, encoding="utf-8") as f:
            reader = csv.reader(f)
            rows = list(reader)

            # 最初のファイルだけヘッダーを入れる
            if not merged:
                merged.append(rows[0])

            # データ部分を追加
            merged.extend(rows[1:])

    # 書き出し
    with open(output_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(merged)

    print("完了:", output_file)
# 実行
merge_sales("sales*.csv", "joined_sales.csv")
