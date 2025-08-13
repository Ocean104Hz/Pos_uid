import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QListWidget, QTableWidget, QTableWidgetItem, QHeaderView, QScrollArea
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPalette

class MongoDatabaseUI(QWidget):
    def __init__(self):
        super().__init__()

        # ตั้งชื่อหน้าต่าง
        self.setWindowTitle("MongoDB UI")
        self.setGeometry(100, 100, 700, 400)

        # ตั้งค่า Layout
        layout = QVBoxLayout()

        # สร้างส่วนสำหรับการสร้างฐานข้อมูลใหม่
        create_db_layout = QHBoxLayout()
        self.label = QLabel("Database name:")
        self.db_name_input = QLineEdit(self)
        self.create_button = QPushButton("CREATE", self)
        self.create_button.clicked.connect(self.create_database)

        create_db_layout.addWidget(self.label)
        create_db_layout.addWidget(self.db_name_input)
        create_db_layout.addWidget(self.create_button)

        # สร้างส่วนแสดงฐานข้อมูล
        self.db_list_label = QLabel("Current Mongo Databases")
        self.db_list_widget = QListWidget(self)
        self.db_list_widget.addItem("jeganovip_123")
        self.db_list_widget.addItem("jeganovip_1234")
        self.db_list_widget.addItem("jeganovip_test")
        self.db_list_widget.addItem("jeganovip_sample")

        # สร้างตารางแสดงข้อมูลฐานข้อมูล
        self.table = QTableWidget(self)
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Database Name", "Size", "Users"])
        self.table.setRowCount(4)
        
        # ตัวอย่างข้อมูลฐานข้อมูล
        data = [
            ("jeganovip_123", "0 bytes", "0"),
            ("jeganovip_1234", "0 bytes", "0"),
            ("jeganovip_test", "0 bytes", "0"),
            ("jeganovip_sample", "0 bytes", "0")
        ]
        
        for row, (name, size, users) in enumerate(data):
            self.table.setItem(row, 0, QTableWidgetItem(name))
            self.table.setItem(row, 1, QTableWidgetItem(size))
            self.table.setItem(row, 2, QTableWidgetItem(users))

        # ซ่อนช่องกรอกชื่อฐานข้อมูล
        self.db_name_input.setPlaceholderText("Enter database name here")

        # ปุ่ม Pagination (Next / Previous)
        pagination_layout = QHBoxLayout()
        self.prev_button = QPushButton("Previous", self)
        self.next_button = QPushButton("Next", self)
        pagination_layout.addWidget(self.prev_button)
        pagination_layout.addWidget(self.next_button)

        # เพิ่ม Layout ต่างๆ
        layout.addLayout(create_db_layout)
        layout.addWidget(self.db_list_label)
        layout.addWidget(self.db_list_widget)
        layout.addWidget(self.table)
        layout.addLayout(pagination_layout)

        self.setLayout(layout)

        # ปรับสีของ UI
        self.set_style()

    def set_style(self):
        """
        ปรับสีของ UI ทุกอย่างที่ต้องการ
        """
        # ปรับสีพื้นหลัง
        palette = QPalette()
        palette.setColor(QPalette.Background, QColor(250, 250, 250))  # สีพื้นหลังอ่อน
        self.setAutoFillBackground(True)
        self.setPalette(palette)

        # ปรับสีของป้ายและข้อความ
        self.label.setStyleSheet("font-size: 18px; color: #333333; font-weight: bold;")
        self.db_list_label.setStyleSheet("font-size: 20px; color: #FF5722; font-weight: bold;")
        
        # ปรับสีของฟอร์มกรอกข้อมูล
        self.db_name_input.setStyleSheet("background-color: #f1f1f1; border: 1px solid #cccccc; padding: 10px; border-radius: 5px; font-size: 16px;")
        
        # ปรับสีของปุ่ม
        self.create_button.setStyleSheet("background-color: #FF5722; color: white; font-size: 16px; padding: 10px 20px; border-radius: 5px;")
        self.create_button.setFixedWidth(120)

        # ปรับสีของรายการ
        self.db_list_widget.setStyleSheet("background-color: #f9f9f9; font-size: 16px;")
        self.db_list_widget.setSelectionBackground(QColor(255, 235, 210))  # สีพื้นหลังเมื่อเลือกรายการ

        # ปรับสีของตาราง
        self.table.setStyleSheet("background-color: #ffffff; font-size: 16px; border-radius: 5px;")
        self.table.horizontalHeader().setStyleSheet("QHeaderView::section {background-color: #FF5722; color: white; padding: 10px;}")  # สีหัวตาราง
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("alternate-background-color: #f1f1f1;")

    def create_database(self):
        db_name = self.db_name_input.text().strip()
        if db_name:
            # เพิ่มฐานข้อมูลที่สร้างลงในรายการ
            self.db_list_widget.addItem(db_name)
            row_position = self.table.rowCount()
            self.table.insertRow(row_position)
            self.table.setItem(row_position, 0, QTableWidgetItem(db_name))
            self.table.setItem(row_position, 1, QTableWidgetItem("0 bytes"))
            self.table.setItem(row_position, 2, QTableWidgetItem("0"))
            self.db_name_input.clear()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MongoDatabaseUI()
    window.show()
    sys.exit(app.exec_())
