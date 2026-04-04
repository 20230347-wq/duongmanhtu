# --- BÀI 3 ---
_tuple = ('ab', 'b', 'e', 'c', 'd', 'e', 'ab')

# Cách 1: Dùng vòng lặp và kiểm tra 
temp_list = []
for x in _tuple:
    if x not in temp_list:
        temp_list.append(x)
_new_tuple = tuple(temp_list)
print("Bài 3 - Chỉ giữ lại 1 phần tử đại diện:", _new_tuple)