import pyperclip
import pandas as pd
import os

# 1. クリップボードからコピーした内容を取得
copied_text = pyperclip.paste()

# 2. 文章を「行」ごとに分ける
lines = copied_text.strip().split("\n")

new_data = []

for line in lines:
    # 空白の行は飛ばす
    if not line.strip():
        continue
    
    # ここで「情報の抜き出し」のルールを決めます
    # 例： 「【必須】安全講習の受講 締切：5/10」 という1行を想定
    category = "未分類"
    if "【" in line and "】" in line:
        category = line.split("】")[0].replace("【", "")
        title_part = line.split("】")[1]
    else:
        title_part = line

    # 締切という文字が入っていたら、それ以降を抜き出す
    deadline = "-"
    if "締切" in title_part:
        parts = title_part.split("締切")
        title = parts[0].strip()
        deadline = parts[1].replace("：", "").replace(":", "").strip()
    else:
        title = title_part.strip()

    # 1行分のデータを作成（とりあえず送信は空欄）
    new_data.append({"送信": "", "カテゴリー": category, "タイトル": title, "締切": deadline})

# 3. CSVに保存する
df = pd.DataFrame(new_data)
file_name = "sample.csv"

# すでにファイルがあれば、後ろに付け足す（追記）
if os.path.exists(file_name):
    df.to_csv(file_name, mode='a', header=False, index=False, encoding="utf-8-sig")
else:
    df.to_csv(file_name, index=False, encoding="utf-8-sig")

print(f"✅ {len(new_data)}件のデータをCSVに記録しました！")
print("エクスプローラーから sample.csv を開いて確認してみてください。")