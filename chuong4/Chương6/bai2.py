# --- BÀI 2 ---
_tuple = ('ab', 'b', 'e', 'c', 'd', 'e', 'ab')
_new_tuple = tuple([x for x in _tuple if _tuple.count(x) == 1])
print("Bài 2 - Loại bỏ các phần tử trùng nhau:", _new_tuple)