from PyQt5.QtWidgets import QApplication, QWidget, QMainWindow, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt
import sys

class ClickableWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Clickable Widget")
        self.setGeometry(100, 100, 200, 100)
        self.setStyleSheet("background-color: lightblue;")
        self.label = QLabel("Click me to open a new window!", self)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setGeometry(0, 0, 200, 100)

    def mousePressEvent(self, event):
        self.open_new_window()

    def open_new_window(self):
        self.new_window = NewWindow()
        self.new_window.show()

class NewWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("New Window")
        self.setGeometry(150, 150, 300, 200)
        self.setStyleSheet("background-color: lightgreen;")
        self.label = QLabel("This is a new window!", self)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setGeometry(0, 0, 300, 200)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = ClickableWidget()
    main_window.show()
    sys.exit(app.exec())
