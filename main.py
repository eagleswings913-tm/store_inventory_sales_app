
from PySide6.QtWidgets import QApplication
import sys
from views.main_window import MainWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # app.focusWindowChanged.connect(handle_focus_change)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())
