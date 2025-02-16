import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QStackedWidget, QWidget, QVBoxLayout
from res import get_icon, load_fonts
from PyQt5.QtGui import QFontDatabase, QFont
from gui.dashboard import UI_DashboardWindow
from gui.board import UI_BoardWindow
from gui.trashbin import UI_TrashWindow

class WindowManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TalkBoard")
        self.setGeometry(100, 100, 1150, 750)
        self.setMinimumWidth(900)  # Minimum width
        self.setMinimumHeight(650)  # Minimum height

        self.stack_widget = QStackedWidget()
        self.setCentralWidget(self.stack_widget)

        # Initialize Dashboard
        self.dashboard_window = UI_DashboardWindow()
        self.trash_window = UI_TrashWindow(self)  
        
        self.dashboard_window.btn_createBoard.clicked.connect(self.create_new_board)  # Connect button to switch
        self.dashboard_window.btn_trashBin.clicked.connect(self.show_trashbin)  # Connect button to switch

        self.stack_widget.addWidget(self.dashboard_window)
        self.stack_widget.addWidget(self.trash_window)
        self.stack_widget.setCurrentWidget(self.dashboard_window)

        self.showMaximized()

    def create_new_board(self):
        board_window = UI_BoardWindow(self)  # Pass the manager for navigation
        self.stack_widget.addWidget(board_window)
        self.stack_widget.setCurrentWidget(board_window)

    def show_dashboard(self):
        print("Switching to Dashboard Bin")
        self.stack_widget.setCurrentWidget(self.dashboard_window)  # Switch back to Dashboard

    def show_trashbin(self):
        print("Switching to Trash Bin")
        self.stack_widget.setCurrentWidget(self.trash_window)

    

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WindowManager()
    window.show()
    window.setWindowIcon(get_icon("Talkboard_Icon.png"))

    # Load fonts globally
    font_families = QFontDatabase.applicationFontFamilies(load_fonts()[0])  
    app.setFont(QFont(font_families[0] if font_families else "Arial", 12))

    sys.exit(app.exec_())
