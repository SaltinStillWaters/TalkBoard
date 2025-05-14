import sys, os
#import initializer #Important! Initializes the models
from PyQt5.QtWidgets import QApplication, QMainWindow, QStackedWidget, QWidget, QVBoxLayout
from PyQt5.QtGui import QFontDatabase, QFont
from PyQt5.QtCore import Qt
from res import get_icon, load_fonts
from gui.board import UI_BoardWindow
from gui import UI_MainWindow

class WindowManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TalkBoard")
        self.setGeometry(100, 100, 1150, 750)   # Sets the window size and positon when restored to a specific size
        self.setMinimumSize(1100, 650)

        # Initialization of QStackedWidget to allow smooth window switching
        self.stack_window_manager = QStackedWidget()
        self.setCentralWidget(self.stack_window_manager)

        self.open_windows = {}  # BoardID: BoardWindow

        # Initialize Dashboard and Trashbin windows
        self.dashboard_window = UI_MainWindow('Dashboard', self)
        self.trash_window = UI_MainWindow('Trashbin', self)

        # Adding widgets to the qstackwidget
        self.stack_window_manager.addWidget(self.dashboard_window)
        self.stack_window_manager.addWidget(self.trash_window)

        # Sets the first widget to be displayed upon opening the software.
        self.stack_window_manager.setCurrentWidget(self.dashboard_window)

        # Maximized the window upon opening the software.
        self.showMaximized()


    def open_board(self, file_name, is_existing_file):
        print('in Main...')
        # Check if this board is already open
        if file_name in self.open_windows:
            board_window = self.open_windows[file_name]
            self.stack_window_manager.setCurrentWidget(board_window)
        else:
            # Create and store new board window
            board_window = UI_BoardWindow(self, file_name, is_existing_file)
            self.stack_window_manager.addWidget(board_window)
            self.open_windows[file_name] = board_window
            self.stack_window_manager.setCurrentWidget(board_window)

        print(self.open_windows)


    def show_dashboard(self):
        # Switching the current window to Dashboard.
        print("Switching to Dashboard")
        self.stack_window_manager.setCurrentWidget(self.dashboard_window)  # Switch back to Dashboard

    def show_trashbin(self):
        # Switching the current window to Trash Bin.
        print("Switching to Trash Bin")
        self.stack_window_manager.setCurrentWidget(self.trash_window)

    def on_board_click(self, event):
        if event.button() == Qt.LeftButton:  # Check if the left mouse button was clicked
            self.create_new_board()

    def close_board(self, board_window):
        for filename, window in list(self.open_windows.items()):
            if window == board_window:
                self.stack_window_manager.removeWidget(window)
                window.deleteLater()
                del self.open_windows[filename]
                print(f"Board {filename} closed and removed from memory.")
                break
        
        print(self.open_windows)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WindowManager()
    window.setWindowIcon(get_icon("Talkboard_Icon.png"))
    
    window.show()

    # Load fonts globally
    # fonts = load_fonts()
    # if fonts:
    #     font_families = QFontDatabase.applicationFontFamilies(fonts[0])
    #     app.setFont(QFont(font_families[0] if font_families else "Arial", 12))

    sys.exit(app.exec_())
