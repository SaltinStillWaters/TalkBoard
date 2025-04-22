import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QStackedWidget, QWidget, QVBoxLayout
from PyQt5.QtGui import QFontDatabase, QFont
from PyQt5.QtCore import Qt
from res import get_icon, load_fonts
from gui.dashboard import UI_DashboardWindow
from gui.board import UI_BoardWindow
from gui.trashbin import UI_TrashWindow
from gui import UI_MainWindow

class WindowManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TalkBoard")
        self.setGeometry(100, 100, 1150, 750)   # Sets the window size and positon when restored to a specific size
        self.setMinimumSize(1100, 650)


        # Initialization of QStackedWidget to allow smooth window switching
        self.stack_widget = QStackedWidget()
        self.setCentralWidget(self.stack_widget)

        # Initialize Dashboard
        self.dashboard_window = UI_MainWindow('Dashboard')
        self.trash_window = UI_MainWindow('Trashbin')
        
        # # Event Handler - Clicked
        self.dashboard_window.btn_switch_window.clicked.connect(self.show_trashbin)  # Connect button to switch
        self.trash_window.btn_switch_window.clicked.connect(self.show_dashboard)  # Connect button to switch
        self.trash_window.btn_back.clicked.connect(self.show_dashboard)  # Connect button to switch
        self.dashboard_window.btn_create_board.clicked.connect(self.create_new_board)  # Connect button to switch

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
        board_window = UI_BoardWindow(self, "untitled.json")  # Pass the manager for navigation
        self.stack_widget.addWidget(board_window)
        self.stack_widget.setCurrentWidget(board_window)

    def show_dashboard(self):
        # Switching the current window to Dashboard.
        print("Switching to Dashboard")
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
    fonts = load_fonts()
    if fonts:
        font_families = QFontDatabase.applicationFontFamilies(fonts[0])
        app.setFont(QFont(font_families[0] if font_families else "Arial", 12))

    sys.exit(app.exec_())
