import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))  

from PyQt5 import QtCore, QtWidgets
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QWidget, QFrame, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QSizePolicy
from gui.styles import load_stylesheet, add_frameShadow
from res import get_icon, set_iconSize, get_pixmap

board_title = "Untitled Board"

class UI_BoardInstace2(QWidget):
    def __init__(self):  # Accept window_manager
        super().__init__()

        # For Title Bar
        self.setWindowTitle("Sample Board Instance")
        self.setObjectName("win_title")
        self.resize(1009, 768)

        # Applying Styles
        gen_stylesheet = load_stylesheet("general.qss")             # Loads the style sheets
        spec_stylesheet = load_stylesheet("mainWin.qss")            # Loads the style sheets
        self.setStyleSheet(gen_stylesheet + "\n" + spec_stylesheet) # Loads the styles

        # For setting up the layouts and elements of the window.
        self.create_board_instance()

    def create_board_instance(self):
        self.wid_board_instance = QWidget(self)
        self.wid_board_instance.setGeometry(QtCore.QRect(240, 120, 200, 300))
        self.wid_board_instance.setObjectName("wid_board_instance")
            # Adds a shadow for depth effect
        self.wid_board_instance.setGraphicsEffect(add_frameShadow(15, 0, 0, 0, 113, 45, 100))

        self.lyt_board_instance = QVBoxLayout(self.wid_board_instance)
        self.lyt_board_instance.setContentsMargins(10, 10, 10, 10)  # Prevents layout overlap
        self.lyt_board_instance.setSpacing(5)

        # --------------------------------------------------------------------------------------
        # Board Image
        self.brd_image = QLabel(self.wid_board_instance)
        self.brd_image.setObjectName("brd_image")
        self.brd_image.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.brd_image.setFixedHeight(155)
        self.brd_image.setPixmap(get_pixmap("board.png").scaled(50, 50, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        self.brd_image.setAlignment(Qt.AlignCenter)  # Center the image
        
        # Horizontal Line Below Board IMage
        self.line_separator = QFrame(self.wid_board_instance)
        self.line_separator.setObjectName("hdr_line_separator")
        self.line_separator.setFixedHeight(2)  # Thickness of the line
        
        # --------------------------------------------------------------------------------------
        # Board Details Frame
        self.frm_board_deets = QFrame(self.wid_board_instance)
        self.frm_board_deets.setObjectName("frm_board_deets")
        self.frm_board_deets.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.lyt_board_deets = QVBoxLayout(self.frm_board_deets)
        self.lyt_board_deets.setContentsMargins(5, 5, 5, 5)
        self.lyt_board_deets.setSpacing(10)

        # --------------------------------------------------------------------------------------
        # Board Title Frame
        self.frm_board_title = QFrame(self.frm_board_deets)
        self.frm_board_title.setObjectName("frm_board_title")
        self.frm_board_title.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.lyt_board_title = QHBoxLayout(self.frm_board_title)
        self.lyt_board_title.setContentsMargins(0, 0, 0, 0)
        self.lyt_board_title.setSpacing(10)

        # Board Title
        self.lbl_board_title = QLabel(self.frm_board_title)
        self.lbl_board_title.setObjectName("lbl_board_title")
        self.lbl_board_title.setText(board_title)
            # Allow QLabel to wrap text
        self.lbl_board_title.setWordWrap(True)  
            # Ensure it expands horizontally but wraps its height
        self.lbl_board_title.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)  
        self.lbl_board_title.adjustSize()  # Adjust to content

        # Board Settings Button
        self.btn_board_instance_settings = QPushButton(self.frm_board_title)
        self.btn_board_instance_settings.setObjectName("btn_board_instance_settings")
        self.btn_board_instance_settings.setIcon(get_icon("more.png"))
        self.btn_board_instance_settings.setIconSize(set_iconSize(15, 15))
        self.btn_board_instance_settings.setFixedSize(30, 30)  # Set a fixed size for the button

        # --------------------------------------------------------------------------------------
        # Board Dates Frame
        self.frm_board_dates = QFrame(self.frm_board_deets)
        self.frm_board_dates.setObjectName("frm_board_dates")
        self.frm_board_dates.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        self.lyt_board_dates = QVBoxLayout(self.frm_board_dates)
        self.lyt_board_dates.setContentsMargins(0, 0, 0, 0)
        self.lyt_board_dates.setSpacing(5)

        self.lbl_date_created = QLabel(self.frm_board_dates)
        self.lbl_date_created.setObjectName("lbl_date_created")
        self.lbl_date_created.setText("DATE CREATED: ")

        self.lbl_date_modified = QLabel(self.frm_board_dates)
        self.lbl_date_modified.setObjectName("lbl_date_modified")
        self.lbl_date_modified.setText("DATE MODIFIED: ")

        # --------------------------------------------------------------------------------------
        # Add Widgets to Layouts
        self.lyt_board_title.addWidget(self.lbl_board_title)
        self.lyt_board_title.addWidget(self.btn_board_instance_settings)
        self.frm_board_title.setLayout(self.lyt_board_title)

        self.lyt_board_dates.addWidget(self.lbl_date_created)
        self.lyt_board_dates.addWidget(self.lbl_date_modified)
        self.frm_board_dates.setLayout(self.lyt_board_dates)

        self.lyt_board_deets.addWidget(self.frm_board_title)
        self.lyt_board_deets.addWidget(self.frm_board_dates)
        self.frm_board_deets.setLayout(self.lyt_board_deets)

        self.lyt_board_instance.addWidget(self.brd_image)
        self.lyt_board_instance.addWidget(self.line_separator)
        self.lyt_board_instance.addWidget(self.frm_board_deets)

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    ui = UI_BoardInstace()

    ui.show()
    sys.exit(app.exec_())
