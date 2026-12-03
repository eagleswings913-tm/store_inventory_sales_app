from datetime import date

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QFont
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, \
    QGridLayout, QSizePolicy, QMessageBox
import sys

from time_helps import DigitalClock
from window_functions import set_title_bar_color, center_on_cursor_screen

from add_product import AddProductView
from products import Product

# def handle_focus_change(qwindow):
#     # qwindow is None when the user clicks outside your entire application
#     if qwindow is None:
#         # print("App lost focus (user switched to another program)")
#         return
#
#     # Get the actual QWidget/QMainWindow instance that is now active
#     active_widget = QApplication.activeWindow()
#
#     if active_widget:
#         print(f"Switched to: {active_widget.windowTitle()}")
#
#         # Call a custom method if the window defines one
#         if hasattr(active_widget, "on_focused"):
#             active_widget.on_focused()

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("A Place to Weave")
        set_title_bar_color(self, 0xDC9570)     #7095DC
        center_on_cursor_screen(self)
        self.setFixedSize(1200, 800)
        self.setStyleSheet("background-color: white")
        self._first_show = True
        self.secondary_window = None
        self.window_types = {"add": [AddProductView,self.process_add_product],}
        self.init_ui()

    def showEvent(self, event):
        super().showEvent(event)
        if self._first_show:
            center_on_cursor_screen(self)
            self._first_show = False

    def init_ui(self):
        grid_layout = QGridLayout(self)
        grid_layout.setContentsMargins(10, 10, 10, 10)
        grid_layout.setSpacing(10)
        grid_layout.setHorizontalSpacing(0)
        grid_layout.setVerticalSpacing(0)
        self.setLayout(grid_layout)

        image_label = QLabel("Image Placeholder")
        image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pixmap = QPixmap("images/logo_resized.png")
        if not pixmap.isNull():
            image_label.setPixmap(
                pixmap.scaled(
                    320,
                    480,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        # Signature: addWidget(widget, row, column, rowSpan, columnSpan)
        grid_layout.addWidget(image_label, 0, 0, 2, 1)

        date_time_grid = QGridLayout()
        day = date.today().strftime("%A")
        day_label = QLabel(f"{day}")
        day_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        day_label.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        day_label.setStyleSheet("color: #7095DC;")
        date_time_grid.addWidget(day_label, 0, 0)
        self.clock = DigitalClock(self)
        date_time_grid.addWidget(self.clock, 2, 0)
        today_mmddyyyy = date.today().strftime("%m/%d/%Y")
        date_time_label = QLabel(f"{today_mmddyyyy}")
        date_time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        date_time_label.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        date_time_label.setStyleSheet("color: #7095DC;")
        date_time_grid.addWidget(date_time_label, 1, 0)
        grid_layout.addLayout(date_time_grid, 2, 0)

        label1 = QLabel("")
        label1.setStyleSheet("background-color: #e1eaf9; border: 3px solid #b6caef;")
        label1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label1.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        grid_layout.addWidget(label1, 0, 1)

        label2 = QLabel("")
        label2.setStyleSheet("background-color: #e2eaf8; border: 3px solid #b6caef;")
        label2.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        grid_layout.addWidget(label2, 0, 2)

        grid_layout.setRowStretch(0, 1)

        label3 = QLabel("")
        label3.setStyleSheet("background-color: #e2eaf8; border: 3px solid #b6caef;")
        label3.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        grid_layout.addWidget(label3, 1, 1)

        label4 = QLabel("")
        label4.setStyleSheet("background-color: #e2eaf8; border: 3px solid #b6caef;")
        label4.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        grid_layout.addWidget(label4, 1, 2)

        grid_layout.setRowStretch(1, 1)

        label5 = QLabel("")
        label5.setStyleSheet("background-color: #e2eaf8; border: 3px solid #b6caef;")
        label5.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        grid_layout.addWidget(label5, 2, 1)

        label6 = QLabel("")
        label6.setStyleSheet("background-color: #e2eaf8; border: 3px solid #b6caef;")
        label6.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        grid_layout.addWidget(label6, 2, 2)

        grid_layout.setRowStretch(2, 1)

        grid_layout.setColumnStretch(0, 1)
        grid_layout.setColumnStretch(1, 1)
        grid_layout.setColumnStretch(2, 1)

        product_container = QWidget()
        product_container.setObjectName("ProductContainer")
        product_container.setStyleSheet("#ProductContainer {background-color: #e1eaf9; border: 3px solid #b6caef;}")
        product_container.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        product_grid = QGridLayout(product_container)
        product_label = QLabel("Products")
        product_label.setStyleSheet("border: none;")
        product_label.setFont(QFont("Arial", 30, QFont.Weight.Bold))
        product_label.setStyleSheet("color: #7095DC;")
        product_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        product_label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        product_grid.addWidget(product_label, 0, 0)
        product_grid.setRowStretch(0, 1)

        product_add_btn = QPushButton("Add Product")
        product_add_btn.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        product_add_btn.setStyleSheet("color: #7095DC;")
        product_add_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        product_add_btn.clicked.connect(self.add_product)
        product_grid.addWidget(product_add_btn, 1, 0)
        product_grid.setRowStretch(1, 1)

        product_edit_btn = QPushButton("Update Product")
        product_edit_btn.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        product_edit_btn.setStyleSheet("color: #7095DC;")
        product_edit_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        product_edit_btn.clicked.connect(self.update_product)
        product_grid.addWidget(product_edit_btn, 2, 0)
        product_grid.setRowStretch(2, 1)

        product_view_btn = QPushButton("View Product")
        product_view_btn.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        product_view_btn.setStyleSheet("color: #7095DC;")
        product_view_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        product_view_btn.clicked.connect(self.view_product)
        product_grid.addWidget(product_view_btn, 3, 0)
        product_grid.setRowStretch(3, 1)

        grid_layout.addWidget(product_container, 0, 1)

        inventory_container = QWidget()
        inventory_container.setObjectName("InventoryContainer")
        inventory_container.setStyleSheet("#InventoryContainer {background-color: #e1eaf9; border: 3px solid #b6caef;}")
        inventory_container.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        inventory_grid = QGridLayout(inventory_container)
        inventory_label = QLabel("Inventory")
        inventory_label.setStyleSheet("border: none;")
        inventory_label.setFont(QFont("Arial", 30, QFont.Weight.Bold))
        inventory_label.setStyleSheet("color: #7095DC;")
        inventory_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        inventory_label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        inventory_grid.addWidget(inventory_label, 0, 0)
        inventory_grid.setRowStretch(0, 1)

        inventory_add_btn = QPushButton("Add Inventory")
        inventory_add_btn.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        inventory_add_btn.setStyleSheet("color: #7095DC;")
        inventory_add_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        inventory_add_btn.clicked.connect(self.add_inventory)
        inventory_grid.addWidget(inventory_add_btn, 1, 0)
        inventory_grid.setRowStretch(1, 1)

        inventory_edit_btn = QPushButton("Edit Inventory")
        inventory_edit_btn.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        inventory_edit_btn.setStyleSheet("color: #7095DC;")
        inventory_edit_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        inventory_edit_btn.clicked.connect(self.edit_inventory)
        inventory_grid.addWidget(inventory_edit_btn, 2, 0)
        inventory_grid.setRowStretch(2, 1)

        inventory_view_btn = QPushButton("View Inventory")
        inventory_view_btn.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        inventory_view_btn.setStyleSheet("color: #7095DC;")
        inventory_view_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        inventory_view_btn.clicked.connect(self.view_inventory)
        inventory_grid.addWidget(inventory_view_btn, 3, 0)
        inventory_grid.setRowStretch(3, 1)

        grid_layout.addWidget(inventory_container, 0, 2)

        sales_container = QWidget()
        sales_container.setObjectName("SalesContainer")
        sales_container.setStyleSheet("#SalesContainer {background-color: #e1eaf9; border: 3px solid #b6caef;}")
        sales_container.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sales_grid = QGridLayout(sales_container)
        sales_label = QLabel("Sales")
        sales_label.setStyleSheet("border: none;")
        sales_label.setFont(QFont("Arial", 30, QFont.Weight.Bold))
        sales_label.setStyleSheet("color: #7095DC;")
        sales_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sales_label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sales_grid.addWidget(sales_label, 0, 0)
        sales_grid.setRowStretch(0, 1)

        sales_add_btn = QPushButton("Add Sale")
        sales_add_btn.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        sales_add_btn.setStyleSheet("color: #7095DC;")
        sales_add_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sales_add_btn.clicked.connect(self.add_sale)
        sales_grid.addWidget(sales_add_btn, 1, 0)
        sales_grid.setRowStretch(1, 1)

        sales_edit_btn = QPushButton("Edit Sale")
        sales_edit_btn.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        sales_edit_btn.setStyleSheet("color: #7095DC;")
        sales_edit_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sales_edit_btn.clicked.connect(self.edit_sale)
        sales_grid.addWidget(sales_edit_btn, 2, 0)
        sales_grid.setRowStretch(2, 1)

        sales_view_btn = QPushButton("View Sales")
        sales_view_btn.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        sales_view_btn.setStyleSheet("color: #7095DC;")
        sales_view_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sales_view_btn.clicked.connect(self.view_sale)
        sales_grid.addWidget(sales_view_btn, 3, 0)
        sales_grid.setRowStretch(3, 1)

        grid_layout.addWidget(sales_container, 1, 1)

        reports_container = QWidget()
        reports_container.setObjectName("ReportsContainer")
        reports_container.setStyleSheet("#ReportsContainer {background-color: #e1eaf9; border: 3px solid #b6caef;}")
        reports_container.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        reports_grid = QGridLayout(reports_container)
        reports_label = QLabel("Reports")
        reports_label.setStyleSheet("border: none;")
        reports_label.setFont(QFont("Arial", 30, QFont.Weight.Bold))
        reports_label.setStyleSheet("color: #7095DC;")
        reports_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        reports_label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        reports_grid.addWidget(reports_label, 0, 0)
        reports_grid.setRowStretch(0, 1)

        reports_view_btn = QPushButton("View Reports")
        reports_view_btn.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        reports_view_btn.setStyleSheet("color: #7095DC;")
        reports_view_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        reports_view_btn.clicked.connect(self.reports)
        reports_grid.addWidget(reports_view_btn, 1, 0)
        reports_grid.setRowStretch(1, 1)

        grid_layout.addWidget(reports_container, 1, 2)

    def open_window(self,window_function:str):
        target = self.window_types.get(window_function)
        action_view = target[0]
        action_process = target[1]
        self.secondary_window = action_view()
        self.secondary_window.form_submitted.connect(action_process)
        self.secondary_window.request_close.connect(self.close_window)
        self.secondary_window.show()

    def close_window(self):
        if self.secondary_window is not None:
            self.secondary_window.close()

    def add_product(self):
        self.open_window("add")

    def update_product(self):
        print("Update product...")

    def view_product(self):
        print("View product...")

    def delete_product(self):
        print("Delete product...")

    def add_inventory(self):
        print("Add inventory...")

    def edit_inventory(self):
        print("Edit inventory...")

    def view_inventory(self):
        print("View inventory...")

    def delete_inventory(self):
        print("Delete inventory...")

    def add_sale(self):
        print("Add sale...")

    def edit_sale(self):
        print("Edit sale...")

    def view_sale(self):
        print("View sale...")

    def delete_sale(self):
        print("Delete sale...")

    def reports(self):
        print("View Reports")

    def process_add_product(self, data):
        # check if product already exists in the database table
        result = Product.search_product(data["barcode"])
        if len(result) == 0:
            # if not, create object from class Product and save to database
            Product.init_db()
            new_product = Product(data)
            new_product.save()
            # save to barcode reference excel workbook
            self.secondary_window.continue_add(True)
        else:
            # else show message and return to product form window
            duplicate_product = result[0][1]
            button = QMessageBox.information(
                self,
                "Error",
                f"Product '{duplicate_product}' with barcode {data["barcode"]} already exists",
                buttons=QMessageBox.StandardButton.Ok,
                defaultButton=QMessageBox.StandardButton.Ok,
            )

            if button == QMessageBox.StandardButton.Ok:
                print("User acknowledged the message")
            self.secondary_window.continue_add(False)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    # app.focusWindowChanged.connect(handle_focus_change)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())
