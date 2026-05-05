from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font
from openpyxl.chart import PieChart, BarChart, Reference

# Excel を作る
wb = Workbook()
ws = wb.active

# データ
data = [
    ["id", "name", "price", "qty", "category"],
    [1, "apple", 120, 3, "fruit"],
    [2, "banana", 80, 5, "fruit"],
    [3, "orange", 150, 2, "fruit"],
    [4, "coffee", 300, 1, "drink"],
    [5, "tea", 200, 4, "drink"]
]

# 書き込み
for row in data:
    ws.append(row)

# subtotal を計算して F列に追加
for row in range(2, ws.max_row + 1):
    price = ws[f"C{row}"].value
    qty = ws[f"D{row}"].value
    ws[f"F{row}"] = price * qty

ws["F1"] = "subtotal"

# カテゴリ別集計
category_totals = {}
for row in range(2, ws.max_row + 1):
    cat = ws[f"E{row}"].value
    subtotal = ws[f"F{row}"].value
    category_totals[cat] = category_totals.get(cat, 0) + subtotal

ws.append([])
ws.append(["カテゴリ別集計"])
for cat, total in category_totals.items():
    ws.append([cat, total])

# subtotal の円グラフ
pie = PieChart()
pie.title = "売上（subtotal）の割合"

data_ref = Reference(ws, min_col=6, min_row=2, max_row=6)
cats_ref = Reference(ws, min_col=2, min_row=2, max_row=6)

pie.add_data(data_ref, titles_from_data=False)
pie.set_categories(cats_ref)
ws.add_chart(pie, "H2")

# カテゴリ別売上の円グラフ（← これが正しい1つだけ）
pie3 = PieChart()
pie3.title = "カテゴリ別売上の割合"

data_ref = Reference(ws, min_col=2, min_row=ws.max_row - len(category_totals) + 1, max_row=ws.max_row)
cats_ref = Reference(ws, min_col=1, min_row=ws.max_row - len(category_totals) + 1, max_row=ws.max_row)

pie3.add_data(data_ref, titles_from_data=False)
pie3.set_categories(cats_ref)

ws.add_chart(pie3, "H20")

# 保存
wb.save("sales_report.xlsx")
print("完了：sales_report.xlsx")
