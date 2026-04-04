def doc_n_dong_dau_tien(ten_file, n):
    try:
        with open(ten_file, 'r', encoding='utf-8') as f:
            # Sử dụng vòng lặp để đọc n dòng
            for i in range(n):
                dong = f.readline()
                if not dong: # Nếu hết dòng trước khi đạt đến n
                    break
                print(dong.strip()) # strip() để loại bỏ ký tự xuống dòng thừa
    except FileNotFoundError:
        print("Lỗi: Không tìm thấy tập tin.")
    except ValueError:
        print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")

# Giả sử bạn đã có file 'demo_file1.txt' (từ Bài 3)
ten_tap_tin = 'demo_file1.txt'

try:
    n = int(input("Nhập số dòng n cần đọc: "))
    doc_n_dong_dau_tien(ten_tap_tin, n)
except ValueError:
    print("Vui lòng nhập số nguyên cho n.")