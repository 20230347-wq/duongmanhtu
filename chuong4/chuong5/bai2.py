def ghi_va_hien_thi_file(ten_file):
    # Bước 1: Nhập nội dung từ bàn phím
    noi_dung = input("Nhập đoạn văn bản bạn muốn ghi vào file: ")

    try:
        # Bước 2: Ghi nội dung vào file
        # Chế độ 'w' (write) sẽ tạo file mới hoặc ghi đè nếu file đã tồn tại
        with open(ten_file, 'w', encoding='utf-8') as f:
            f.write(noi_dung)
        print(f"\n--- Đã ghi vào file '{ten_file}' thành công ---\n")

        # Bước 3: Đọc và hiển thị nội dung vừa ghi
        with open(ten_file, 'r', encoding='utf-8') as f:
            noi_dung_doc_duoc = f.read()
            print("Nội dung trong file là:")
            print(noi_dung_doc_duoc)

    except Exception as e:
        print(f"Có lỗi xảy ra: {e}")

# --- Thực thi chương trình ---
ten_tap_tin = 'bai_tap_2.txt'
ghi_va_hien_thi_file(ten_tap_tin)