import csv

def filter_csv(input_file, output_file, category):
    rows = []

    with open(input_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)

        # ヘッダーを保持
        rows.append(reader.fieldnames)

        # 条件に合う行だけ抽出
        for row in reader:
            if row["category"] == category:
                rows.append([
                    row["id"],
                    row["name"],
                    row["price"],
                    row["qty"],
                    row["category"]
                ])

    # 結果を書き出す
    with open(output_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    print("完了:", output_file, "に書き出しました")

# 実行例（fruit だけ抽出）
filter_csv("merged_sales.csv", "fruit_only.csv", "fruit")
