import pandas as pd

# CSV読み込み
df = pd.read_csv("sales.csv")

# subtotal追加
df["subtotal"] = df["price"] * df["qty"]

# カテゴリ別集計
summary = df.groupby("category")["subtotal"].sum()

# 確認
print(df)
print(summary)

# Excel出力
with pd.ExcelWriter("sales_report.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, index=False, sheet_name="data")
    summary.to_excel(writer, sheet_name="summary")

print("完了")

# ========================
# ↓↓↓ ここから追加 ↓↓↓
# ========================

from openpyxl import load_workbook
from openpyxl.chart import PieChart, Reference

# Excel開く
wb = load_workbook("sales_report.xlsx")
ws = wb["summary"]

# 円グラフ作成
pie = PieChart()
pie.title = "カテゴリ別売上"

data = Reference(ws, min_col=2, min_row=1, max_row=3)
labels = Reference(ws, min_col=1, min_row=2, max_row=3)

pie.add_data(data, titles_from_data=True)
pie.set_categories(labels)

ws.add_chart(pie, "D2")

wb.save("sales_report.xlsx")