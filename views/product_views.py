from PySide6.QtCore import Signal
from PySide6.QtWidgets import QMainWindow, QLabel, QLineEdit, QWidget, QVBoxLayout, QFormLayout, QHBoxLayout, \
    QPushButton, QMessageBox

from utilities.window_functions import set_title_bar_color,center_on_cursor_screen

def information_message_box(message_type, message_title):
    button = QMessageBox.information(
        None,
        message_type,
        message_title,
        buttons=QMessageBox.StandardButton.Ok,
        defaultButton=QMessageBox.StandardButton.Ok,
    )
    return button

class ViewProduct(QMainWindow):
    form_submitted = Signal(dict)
    request_close = Signal()
    def __init__(self):
        super().__init__()
        self.setWindowTitle("View Product")
        set_title_bar_color(self, 0xDC9570)  # 7095DC
        center_on_cursor_screen(self)
        self.init_ui()

    def init_ui(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(40,20,40,20)
        self.form_layout = QFormLayout()
        self.form_layout.setContentsMargins(0,20,0,20)

        self.barcode_label = QLabel("<b>Barcode</b>")
        self.barcode = QLineEdit()
        self.barcode.setObjectName("barcode")
        self.form_layout.addRow(self.barcode_label, self.barcode)

        button_layout = QHBoxLayout()
        # Submit button
        self.submit_button = QPushButton("Submit")
        self.submit_button.clicked.connect(self.handle_submit)
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.handle_cancel)

        button_layout.addWidget(self.submit_button)
        button_layout.addWidget(self.cancel_button)

        self.main_layout.addLayout(button_layout)

    def handle_submit(self):
        barcode = self.barcode.text()
        self.form_submitted.emit(barcode)

    def handle_cancel(self):
        QMessageBox.information(self, "Cancel", f"Canceled, Return to main window")
        self.request_close.emit()