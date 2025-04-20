from PyQt5.QtWidgets import (
    QApplication, QWidget, QMainWindow, QSizePolicy, QVBoxLayout,
    QScrollArea, QFrame
)
from PyQt5.QtCore import Qt
from windows.widgets import UI_BoardInstance_WITHOUT, FlowLayout
from gui.styles import load_stylesheet
import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dynamic Flow Layout Example")
        self.resize(800, 600)

        # Load stylesheets
        gen_stylesheet = load_stylesheet("general.qss")
        spec_stylesheet = load_stylesheet("mainWin.qss")
        board_stylesheet = load_stylesheet("board_instance.qss")
        self.setStyleSheet(gen_stylesheet + "\n" + spec_stylesheet + "\n" + board_stylesheet)

        # Central widget and main layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.central_widget.setLayout(self.main_layout)

        # Dashboard frame
        self.frm_dashboard = QFrame(self.central_widget)
        self.frm_dashboard.setObjectName("frm_body")
        self.frm_dashboard.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # Main dashboard layout
        self.main_dash_layout = QVBoxLayout(self.frm_dashboard)
        self.main_dash_layout.setContentsMargins(50, 20, 50, 20)
        self.main_dash_layout.setSpacing(0)

        # Create a list to hold board instances
        self.boards = []
        for i in range(3):
            board = UI_BoardInstance_WITHOUT('dashboard', f'Board {i + 1}')
            self.boards.append(board)

        # Flow layout for the boards
        self.flow_layout = FlowLayout(margin=0, spacing=20)
        for board in self.boards:
            self.flow_layout.addWidget(board)

        # Board instance holder widget
        self.board_instance_holder = QWidget()
        self.board_instance_holder.setObjectName("flow_widget")
        self.board_instance_holder.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        self.board_instance_holder.setLayout(self.flow_layout)

        # Scroll area to hold the board instance holder
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)  # Allow vertical scrolling
        self.scroll_area.setWidget(self.board_instance_holder)

        # Add scroll area to dashboard layout
        self.main_dash_layout.addWidget(self.scroll_area)
        self.frm_dashboard.setLayout(self.main_dash_layout)

        # Add dashboard frame to the main layout
        self.main_layout.addWidget(self.frm_dashboard, 1)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())