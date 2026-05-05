from openpyxl import Workbook

# 新しい Excel を作成
wb = Workbook()
ws = wb.active

# セルに書き込み
ws["A1"] = "商品名"
ws["B1"] = "価格"

ws["A2"] = "apple"
ws["B2"] = 120

# 保存
wb.save("sample_excel.xlsx")

print("完了：sample_excel.xlsx")
