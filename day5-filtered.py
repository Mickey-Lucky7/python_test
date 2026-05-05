# ポータルから集めた情報のリスト（Excelの1行1行だと思ってください）
all_info = [
    {"category": "必須", "title": "安全講習の受講", "deadline": "5/10", "is_send": True},
    {"category": "お知らせ", "title": "食堂の特別メニュー", "deadline": "-", "is_send": False},
    {"category": "業務連絡", "title": "CAEソフト不具合の件", "deadline": "5/1", "is_send": True},
]

print("📧 【自動作成】メール送信案\n" + "-"*30)

# ここに「is_sendがTrueなら表示する」という処理を書いてみましょう！
# ヒント：Day8でやった filtered = [item for item in ... if ...] が使えます

# 1. 送信対象（is_send が True）のものだけを抽出する（WHERE句の考え方）
send_list = [item for item in all_info if item["is_send"] == True]

# 2. 抽出したデータを1つずつ取り出して、メールっぽい文章にする
# メールの本文を入れる「空のバケツ」を用意
mail_body = ""

for item in send_list:
    # バケツに文章を付け足していく（+= を使います）
    mail_body += f"■【{item['category']}】{item['title']} (締切: {item['deadline']})\n"

# 最後にまとめて表示（これがメールの本文になります）
print("作成されたメール本文はこちら：")
print(mail_body)