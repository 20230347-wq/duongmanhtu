# --- BÀI 12 ---
_list_dau_vao = ['abc', 'xyz', 'aba', '1221', 'ii', 'ii2', '5yhy5']
min_len = int(input("Nhập độ dài tối thiểu (ví dụ 4): "))
count = 0
for s in _list_dau_vao:
    if len(s) >= min_len and s[0] == s[-1]:
        count += 1
print(f"Số chuỗi thỏa mãn điều kiện là: {count}")