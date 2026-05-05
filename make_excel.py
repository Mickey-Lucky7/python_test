import csv  # ← これを一番上に足してください
import pandas as pd

data = [
    {"送信": "○", "カテゴリー": "必須", "タイトル": "安全講習の受講", "締切": "5/10"},
    {"送信": "", "カテゴリー": "お知らせ", "タイトル": "食堂の特別メニュー", "締切": "-"},
    {"送信": "○", "カテゴリー": "業務連絡", "タイトル": "CAEソフト不具合の件", "締切": "5/1"}
]

# 今の sample.csv を上書きで作ってしまいます
pd.DataFrame(data).to_csv("sample.csv", index=False, encoding="utf-8-sig")
print("✅ きれいな sample.csv を作り直しました！")

# ⑦ CSVに書き出し
with open("top2.csv", "w", newline="", encoding="utf-8") as f:
    fieldnames = ["name", "total"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)

    writer.writeheader()

    for item in top2:
        writer.writerow({
            "name": item["name"],
            "total": item["total"]
        })

print("CSV出力完了")