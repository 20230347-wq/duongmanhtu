import sys
import sqlite3
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem

# Import class giao diện từ file quanlynhansu.py của bạn
from quanlynhansu import Ui_MainWindow 

class MainApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # 1. Khởi tạo Database và Bảng (nếu chưa có)
        self.tao_database()

        # 2. Kết nối các nút bấm với chức năng
        self.ui.btnThem.clicked.connect(self.them_nhansu)
        self.ui.btnSua.clicked.connect(self.sua_nhansu)
        self.ui.btnXoa.clicked.connect(self.xoa_nhansu)
        self.ui.btnTim.clicked.connect(self.tim_kiem_nhansu)

        # Kết nối sự kiện click vào bảng để tự động điền dữ liệu lên form
        self.ui.tableNhanSu.cellClicked.connect(self.dien_thong_tin_tu_bang)

        # 3. Load dữ liệu lên bảng khi mở ứng dụng
        self.load_du_lieu()

    # ================= 1. XỬ LÝ DATABASE =================
    def tao_database(self):
        """Tạo file SQLite và bảng NhanSu nếu chưa tồn tại"""
        conn = sqlite3.connect('QuanLyNhanSu.db')
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS NhanSu (
                cccd TEXT PRIMARY KEY,
                ho_ten TEXT,
                ngay_sinh TEXT,
                gioi_tinh TEXT,
                dia_chi TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def get_db_connection(self):
        return sqlite3.connect('QuanLyNhanSu.db')

    # ================= 2. CÁC CHỨC NĂNG CHÍNH =================
    
    def load_du_lieu(self, query="SELECT * FROM NhanSu", params=()):
        """Hiển thị danh sách nhân sự lên tableNhanSu"""
        conn = self.get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        
        # Xóa dữ liệu cũ trên bảng
        self.ui.tableNhanSu.setRowCount(0) 

        # Đổ dữ liệu mới vào bảng
        for row_number, row_data in enumerate(rows):
            self.ui.tableNhanSu.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                self.ui.tableNhanSu.setItem(row_number, column_number, QTableWidgetItem(str(data)))
        
        conn.close()

    def them_nhansu(self):
        """Thêm mới nhân sự vào database"""
        cccd = self.ui.txtCCCD.text().strip()
        ho_ten = self.ui.txtHoTen.text().strip()
        ngay_sinh = self.ui.txtNgaySinh.text().strip()
        gioi_tinh = self.ui.txtGioiTinh.text().strip()
        dia_chi = self.ui.txtDiaChi.text().strip()

        if not cccd or not ho_ten:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập ít nhất số CCCD và Họ tên!")
            return

        try:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO NhanSu (cccd, ho_ten, ngay_sinh, gioi_tinh, dia_chi)
                VALUES (?, ?, ?, ?, ?)
            ''', (cccd, ho_ten, ngay_sinh, gioi_tinh, dia_chi))
            conn.commit()
            conn.close()

            QMessageBox.information(self, "Thành công", "Đã thêm mới nhân sự!")
            self.load_du_lieu()
            self.xoa_trang_form()
            
        except sqlite3.IntegrityError:
            QMessageBox.critical(self, "Lỗi", "Số CCCD này đã tồn tại trong hệ thống!")

    def sua_nhansu(self):
        """Cập nhật thông tin nhân sự dựa trên CCCD"""
        cccd = self.ui.txtCCCD.text().strip()
        ho_ten = self.ui.txtHoTen.text().strip()
        ngay_sinh = self.ui.txtNgaySinh.text().strip()
        gioi_tinh = self.ui.txtGioiTinh.text().strip()
        dia_chi = self.ui.txtDiaChi.text().strip()

        if not cccd:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập số CCCD của nhân sự cần sửa!")
            return

        conn = self.get_db_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE NhanSu 
            SET ho_ten=?, ngay_sinh=?, gioi_tinh=?, dia_chi=?
            WHERE cccd=?
        ''', (ho_ten, ngay_sinh, gioi_tinh, dia_chi, cccd))
        
        if cursor.rowcount > 0:
            QMessageBox.information(self, "Thành công", "Cập nhật thông tin thành công!")
        else:
            QMessageBox.warning(self, "Lỗi", "Không tìm thấy nhân sự với CCCD này!")
            
        conn.commit()
        conn.close()
        self.load_du_lieu()
        self.xoa_trang_form()

    def xoa_nhansu(self):
        """Xóa nhân sự theo CCCD"""
        cccd = self.ui.txtCCCD.text().strip()
        if not cccd:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhân sự trên bảng hoặc nhập CCCD cần xóa!")
            return

        reply = QMessageBox.question(self, 'Xác nhận', 
                                     f"Bạn có chắc chắn muốn xóa nhân sự có CCCD: {cccd}?", 
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, 
                                     QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM NhanSu WHERE cccd=?", (cccd,))
            
            if cursor.rowcount > 0:
                QMessageBox.information(self, "Thành công", "Đã xóa nhân sự!")
            else:
                QMessageBox.warning(self, "Lỗi", "Không tìm thấy nhân sự để xóa!")
                
            conn.commit()
            conn.close()
            self.load_du_lieu()
            self.xoa_trang_form()

    def tim_kiem_nhansu(self):
        """Tìm kiếm tương đối theo CCCD, Tên hoặc Địa chỉ"""
        cccd = self.ui.txtCCCD.text().strip()
        ho_ten = self.ui.txtHoTen.text().strip()
        dia_chi = self.ui.txtDiaChi.text().strip()

        query = "SELECT * FROM NhanSu WHERE 1=1"
        params = []

        if cccd:
            query += " AND cccd LIKE ?"
            params.append(f"%{cccd}%")
        if ho_ten:
            query += " AND ho_ten LIKE ?"
            params.append(f"%{ho_ten}%")
        if dia_chi:
            query += " AND dia_chi LIKE ?"
            params.append(f"%{dia_chi}%")

        self.load_du_lieu(query, tuple(params))

    # ================= 3. HÀM HỖ TRỢ GIAO DIỆN =================
    
    def dien_thong_tin_tu_bang(self, row, column):
        """Tự động lấy dữ liệu từ dòng được chọn điền lên các ô TextBox"""
        # Kiểm tra xem ô đó có dữ liệu không trước khi lấy text
        if self.ui.tableNhanSu.item(row, 0):
            self.ui.txtCCCD.setText(self.ui.tableNhanSu.item(row, 0).text())
        if self.ui.tableNhanSu.item(row, 1):
            self.ui.txtHoTen.setText(self.ui.tableNhanSu.item(row, 1).text())
        if self.ui.tableNhanSu.item(row, 2):
            self.ui.txtNgaySinh.setText(self.ui.tableNhanSu.item(row, 2).text())
        if self.ui.tableNhanSu.item(row, 3):
            self.ui.txtGioiTinh.setText(self.ui.tableNhanSu.item(row, 3).text())
        if self.ui.tableNhanSu.item(row, 4):
            self.ui.txtDiaChi.setText(self.ui.tableNhanSu.item(row, 4).text())

    def xoa_trang_form(self):
        """Xóa trắng các ô nhập liệu"""
        self.ui.txtCCCD.clear()
        self.ui.txtHoTen.clear()
        self.ui.txtNgaySinh.clear()
        self.ui.txtGioiTinh.clear()
        self.ui.txtDiaChi.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec())