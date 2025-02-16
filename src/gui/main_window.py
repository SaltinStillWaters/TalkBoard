from PyQt5.QtWidgets import QMainWindow, QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QWidget, QGroupBox
from PyQt5.QtGui import QFont
from res import get_icon, get_pixmap, set_iconSize
from gui.styles import load_stylesheet


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # For Window
        self.setWindowTitle("TalkBoard")
        self.setWindowIcon(get_icon("snake.png"))       # Change logo
        self.showMaximized()                            # Full Screen Mode
        stylesheet = load_stylesheet("main_window.qss") # Loads the style sheets
        self.setStyleSheet(stylesheet)                  # Loads the styles