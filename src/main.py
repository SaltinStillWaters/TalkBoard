import sys

# from linker.link import *
# sys.exit(1)

import initializer #Important! Initializes the models
from PyQt5.QtWidgets import QApplication, QMainWindow, QStackedWidget, QWidget, QVBoxLayout
from PyQt5.QtGui import QFontDatabase, QFont
from PyQt5.QtCore import Qt
from res import get_icon, load_fonts
from gui.dashboard import UI_DashboardWindow
from gui.board import UI_BoardWindow
from gui.trashbin import UI_TrashWindow

class WindowManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TalkBoard")
        self.setGeometry(100, 100, 1150, 750)   # Sets the window size and positon when restored to a specific size
        self.setMinimumWidth(900)  # Minimum width
        self.setMinimumHeight(650)  # Minimum height

        # Initialization of QStackedWidget to allow smooth window switching
        self.stack_widget = QStackedWidget()
        self.setCentralWidget(self.stack_widget)

        # Initialize Dashboard
        self.dashboard_window = UI_DashboardWindow()
        self.trash_window = UI_TrashWindow(self)  
        
        # Event Handler - Clicked
        self.dashboard_window.btn_create_board.clicked.connect(self.create_new_board)  # Connect button to switch
        self.dashboard_window.btn_trash_bin.clicked.connect(self.show_trashbin)  # Connect button to switch
        self.dashboard_window.wid_board_instance.mousePressEvent = self.on_board_click

        # Adding widgets to the qstackwidget
        self.stack_widget.addWidget(self.dashboard_window)
        self.stack_widget.addWidget(self.trash_window)

        # Sets the first widget to be displayed upon opening the software.
        self.stack_widget.setCurrentWidget(self.dashboard_window)

        # Maximized the window upon opening the software.
        self.showMaximized()

    def create_new_board(self):
        # When the "+" button is clicked in the dashboard window...
        # Creates a new board window and add them to the stack window.
        board_window = UI_BoardWindow(self)  # Pass the manager for navigation
        self.stack_widget.addWidget(board_window)
        self.stack_widget.setCurrentWidget(board_window)

    def show_dashboard(self):
        # Switching the current window to Dashboard.
        print("Switching to Dashboard Bin")
        self.stack_widget.setCurrentWidget(self.dashboard_window)  # Switch back to Dashboard

    def show_trashbin(self):
        # Switching the current window to Trash Bin.
        print("Switching to Trash Bin")
        self.stack_widget.setCurrentWidget(self.trash_window)

    def on_board_click(self, event):
        if event.button() == Qt.LeftButton:  # Check if the left mouse button was clicked
            self.create_new_board()

    

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WindowManager()
    window.setWindowIcon(get_icon("Talkboard_Icon.png"))
    
    window.show()

    # Load fonts globally
    font_families = QFontDatabase.applicationFontFamilies(load_fonts()[0])  
    app.setFont(QFont(font_families[0] if font_families else "Arial", 12))

    sys.exit(app.exec_())
