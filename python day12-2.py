from openpyxl import Workbook
from openpyxl.styles import PatternFill

# Excel を作る
wb = Workbook()
ws = wb.active

# データ (Python のリスト)
data = [
    ["商品名", "価格"],
    ["apple", 120],
    ["banana", 80],
    ["orange", 150]
]

# 1行ずつ書き込む
for row in data:
    ws.append(row)

# 150円以上の行を赤くする
red = PatternFill(start_color="FF9999", end_color="FF9999", fill_type="solid")

for row in range(2, ws.max_row + 1):
    price = ws[f"B{row}"].value
    if price >= 150:
        ws[f"A{row}"].fill = red
        ws[f"B{row}"].fill = red

# 列幅を自動調整する
for column in ws.columns:
    max_length = 0
    column_letter = column[0].column_letter
    for cell in column:
        if cell.value:
            max_length = max(max_length, len(str(cell.value)))
    ws.column_dimensions[column_letter].width = max_length + 2


# 列幅を自動調整する
for column in ws.columns:
    max_length = 0
    column_letter = column[0].column_letter
    for cell in column:
        if cell.value:
            max_length = max(max_length, len(str(cell.value)))
    ws.column_dimensions[column_letter].width = max_length + 2


# 交互に色をつける（ゼブラ柄）
gray = PatternFill(start_color="DDDDDD", end_color="DDDDDD", fill_type="solid")

for row in range(2, ws.max_row + 1):
    if row % 2 == 1:  # 奇数行だけ色をつける
        ws[f"A{row}"].fill = gray
        ws[f"B{row}"].fill = gray

# 合計行を追加する
total = 0
for row in range(2, ws.max_row + 1):
    price = ws[f"B{row}"].value
    total += price

ws.append(["合計", total])
from openpyxl.styles import Font

# 合計行の装飾（太字＋黄色背景）
last_row = ws.max_row
highlight = PatternFill(start_color="FFFFCC", end_color="FFFFCC", fill_type="solid")

ws[f"A{last_row}"].font = Font(bold=True)
ws[f"B{last_row}"].font = Font(bold=True)

ws[f"A{last_row}"].fill = highlight
ws[f"B{last_row}"].fill = highlight
from openpyxl.chart import BarChart, Reference

# 棒グラフを作成
chart = BarChart()
chart.title = "価格の比較"
chart.x_axis.title = "商品名"
chart.y_axis.title = "価格"

# データ範囲（価格）
data = Reference(ws, min_col=2, min_row=1, max_row=ws.max_row - 1)

# ラベル範囲（商品名）
cats = Reference(ws, min_col=1, min_row=2, max_row=ws.max_row - 1)

chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)

# グラフをシートに追加
ws.add_chart(chart, "D2")
from openpyxl.chart import PieChart, Reference

# 円グラフを作成
pie = PieChart()
pie.title = "価格の割合"

# データ（価格）
data = Reference(ws, min_col=2, min_row=2, max_row=ws.max_row - 1)

# ラベル（商品名）
labels = Reference(ws, min_col=1, min_row=2, max_row=ws.max_row - 1)

pie.add_data(data, titles_from_data=False)
pie.set_categories(labels)

# シートに追加（棒グラフの下に配置）
ws.add_chart(pie, "D20")
from openpyxl.chart import PieChart, Reference



# シートに追加
from openpyxl.chart import PieChart, Reference

from openpyxl.chart import PieChart, Reference

# subtotal の円グラフ
pie2 = PieChart()
pie2.title = "売上（subtotal）の割合"

# subtotal（F列）
data = Reference(ws, min_col=6, min_row=2, max_row=ws.max_row - 1)

# 商品名（B列）
labels = Reference(ws, min_col=2, min_row=2, max_row=ws.max_row - 1)

pie2.add_data(data, titles_from_data=False)
pie2.set_categories(labels)

# シートに追加（右側に配置）
ws.add_chart(pie2, "J2")

from openpyxl.chart import PieChart, Reference

# subtotal の円グラフ
pie2 = PieChart()
pie2.title = "売上（subtotal）の割合"

# subtotal（F列）
data = Reference(ws, min_col=6, min_row=2, max_row=ws.max_row - 1)

# 商品名（B列）
labels = Reference(ws, min_col=2, min_row=2, max_row=ws.max_row - 1)

pie2.add_data(data, titles_from_data=False)
pie2.set_categories(labels)

# シートに追加
ws.add_chart(pie2, "J2")
# カテゴリ別集計を下に追加
ws.append([])
ws.append(["カテゴリ別集計"])
for cat, total in category_totals.items():
    ws.append([cat, total])

# ★★★ ここに subtotal 円グラフを入れる ★★★

from openpyxl.chart import PieChart, Reference

pie2 = PieChart()
pie2.title = "売上（subtotal）の割合"

# subtotal（F列）
data = Reference(ws, min_col=6, min_row=2, max_row=ws.max_row - 1)

# 商品名（B列）
labels = Reference(ws, min_col=2, min_row=2, max_row=ws.max_row - 1)

pie2.add_data(data, titles_from_data=False)
pie2.set_categories(labels)

ws.add_chart(pie2, "J2")

# 保存
wb.save("sales_report.xlsx")

# 保存
wb.save("fruit_list_colored.xlsx")

print("完了：fruit_list_colored.xlsx")
