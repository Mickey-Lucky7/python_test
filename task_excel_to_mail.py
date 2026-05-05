import pandas as pd

# 1. さっき作った「きれいなcsv」を読み込む
file_name = "sample.csv"
df = pd.read_csv(file_name, encoding="utf-8-sig")

# 2. 絞り込み（今度は名前が一致するので大丈夫です！）
send_targets = df[df["送信"] == "○"]

# 3. メールの組み立て
mail_body = ""
print("📧 【自動生成】部内展開メール案\n" + "-"*30)

for index, row in send_targets.iterrows():
    # row["タイトル"] など、CSVの列名と正確に一致させています
    mail_body += f"■【{row['カテゴリー']}】{row['タイトル']} (締切: {row['締切']})\n"

if mail_body == "":
    print("送信対象（○）はありませんでした。")
else:
    print(mail_body)
    print("-" * 30)
    print("✅ 全ての工程が完了しました！")

import win32com.client as win32

# --- 前回のコードの続き（mail_bodyが完成している前提） ---

if mail_body != "":
    # Outlookを起動するおまじない
    outlook = win32.Dispatch('outlook.application')
    mail = outlook.CreateItem(0)
    
    mail.To = 'destination@example.com'      # 送信先（ご自身のメールでテストを！）
    mail.Subject = '【自動生成】本日の連絡事項'  # 件名
    mail.Body = mail_body                    # Pythonで作った本文を流し込む
    
    # 画面に表示する（いきなり送らず、確認してから送れるので安心です）
    mail.Display()
    
    print("✅ Outlookの下書き画面を表示しました。")