import pyperclip

# 1. クリップボードの中身（コピーした文字）を読み込む
text = pyperclip.paste()

print("--- 現在コピーされている内容 ---")
print(text)
print("------------------------------")

# 2. もしコピーした文字に「安全」という言葉が入っていたら...
if "安全" in text:
    print("👉 安全に関する連絡事項を検知しました！")