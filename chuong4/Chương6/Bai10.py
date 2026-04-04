_list_goc = [11, 2, 23, 45, 6, 9]
_list_copy = _list_goc.copy()
print("--- Kết quả Bài 10 ---")
print("List gốc ban đầu: ", _list_goc)
print("List mới sau khi copy: ", _list_copy) 
_list_copy.append(100) 
print("\n--- Sau khi thử thêm số 100 vào list copy ---")
print("List gốc (không bị ảnh hưởng):", _list_goc)
print("List copy (đã thay đổi):      ", _list_copy)