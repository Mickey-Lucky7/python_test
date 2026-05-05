# subtotal（F列）の合計を計算する
total = 0
for row in range(2, ws.max_row + 1):
    subtotal = ws[f"F{row}"].value
    if isinstance(subtotal, (int, float)):
        total += subtotal

# 合計行を追加
ws.append(["合計", "", "", "", "", total])
