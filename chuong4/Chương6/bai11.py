# --- BÀI 11 ---
_list = ['python', 'code', 'logic', 'ai', 'gemini', 'vs']
n = int(input("Nhập vào số n: "))
_new_list = []
for word in _list:
    if len(word) > n:
        _new_list.append(word)
print(f"Các từ có độ dài lớn hơn {n} là: {_new_list}")