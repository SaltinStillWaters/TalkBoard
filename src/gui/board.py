import sys
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QWidget, QFrame, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QSizePolicy, QScrollArea
from res import get_icon, set_iconSize
from gui.styles import load_stylesheet, add_frameShadow
from logic import BoardFile, mic_event, undo_event, redo_event, save_event, export_event, zoom_in_event, zoom_out_event

from PyQt5.QtWidgets import QGraphicsDropShadowEffect
from PyQt5.QtGui import QColor

class UI_BoardWindow(QWidget):
    def __init__(self, window_manager, board_title = "Untitled Board"):
        super().__init__()
        self.board_title = board_title
        self.setWindowTitle("TalkBoard - " + board_title)
        self.window_manager = window_manager  # Store reference to Main Window Manager

        # Load stylesheets
        stylesheet = load_stylesheet("board.qss")
        self.setStyleSheet(stylesheet)

        self.setupUi()

    def setupUi(self):
        self.centralwidget = self
        self.centralwidget.setObjectName("centralwidget")

        # Main Layout
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # Create header & body
        self.show_header()
        self.show_body()

        self.main_layout.addWidget(self.frm_header)
        
        self.scroll_body = QScrollArea()
        self.scroll_body.setWidget(self.frm_body)
        self.scroll_body.setWidgetResizable(True)
        self.main_layout.addWidget(self.scroll_body)
        
        self.show_toolbar()
        
        self.frm_header.raise_()
    
        self.centralwidget.setLayout(self.main_layout)

        self.toolbar.setFixedSize(400, 100)

        self.positionToolbar()
    
    def positionToolbar(self):
        toolbar_width = self.toolbar.width()
        toolbar_height = self.toolbar.height()
        self.toolbar.setGeometry(
            (self.width() - toolbar_width) // 2,  # Center horizontally
            self.height() - toolbar_height - 50,  # Bottom of the window
            toolbar_width,
            toolbar_height
        )
        
        
    def resizeEvent(self, event):
        self.positionToolbar()
        super().resizeEvent(event)


    def show_header(self):
        self.frm_header = QFrame(self.centralwidget)
        self.frm_header.setObjectName("frm_header")
        self.frm_header.setFixedHeight(100)
        self.frm_header.setGraphicsEffect(add_frameShadow(15, 0, 0, 0, 0, 0, 100))


        # Layout for Header
        self.lyt_header = QVBoxLayout(self.frm_header)  # Use Vertical Layout to stack elements
        self.lyt_header.setContentsMargins(50, 20, 50, 5)  # Set margins (left, top, right, bottom)
        self.lyt_header.setSpacing(10)

        # Top Row Layout (Buttons + Title)
        self.lyt_hdrContent = QHBoxLayout()
        self.lyt_hdrContent.setContentsMargins(10, 0, 10, 0)
        self.lyt_hdrContent.setSpacing(10)

        # Back button
        self.btn_home = QPushButton(self.frm_header)
        self.btn_home.setObjectName("btn_home")
        self.btn_home.setIcon(get_icon("back.png"))
        self.btn_home.setIconSize(set_iconSize(35, 35))
        self.btn_home.clicked.connect(self.window_manager.show_dashboard)
        self.lyt_hdrContent.addWidget(self.btn_home)

        # **Horizontal Line Below Header**
        self.vline_separator = QFrame(self.frm_header)
        self.vline_separator.setObjectName("hdr_vlineSeparator")
        self.vline_separator.setFixedHeight(2)  # Thickness of the line
        self.lyt_hdrContent.addWidget(self.vline_separator)

        # Board Title
        self.lbl_boardTitle = QLabel(self.frm_header)
        self.lbl_boardTitle.setObjectName("lbl_boardTitle")
        self.lbl_boardTitle.setText(self.board_title)
        self.lbl_boardTitle.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.lyt_hdrContent.addWidget(self.lbl_boardTitle)

        # Board Settings Button
        self.btn_boardSettings = QPushButton(self.frm_header)
        self.btn_boardSettings.setObjectName("btn_boardSettings")
        self.btn_boardSettings.setIcon(get_icon("more.png"))
        self.btn_boardSettings.setIconSize(set_iconSize(25, 25))
        self.lyt_hdrContent.addWidget(self.btn_boardSettings)

        # Add Top Layout to Header Layout
        self.lyt_header.addLayout(self.lyt_hdrContent)

        # # **Horizontal Line Below Header**
        # self.line_separator = QFrame(self.frm_header)
        # self.line_separator.setObjectName("hdr_lineSeparator")
        # self.line_separator.setFixedHeight(2)  # Thickness of the line
        # self.lyt_header.addWidget(self.line_separator)

        self.frm_header.setLayout(self.lyt_header)


    def show_body(self):
        self.frm_body = QWidget(self)
        self.lyt_body = QVBoxLayout(self.frm_body)

        # Board File Area
        self.board_file = BoardFile(self.frm_body)
        self.board_file.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        self.lyt_body.addWidget(self.board_file, 1)

        # Toolbar
        # self.show_toolbar()
        # self.lyt_body.addWidget(self.toolbar, alignment=QtCore.Qt.AlignCenter)

        self.frm_body.setLayout(self.lyt_body)

    def show_toolbar(self):
        self.toolbar = QWidget(self)
        self.toolbar.setObjectName("toolbar")
        self.toolbar.setContentsMargins(20, 0, 20, 0)
        self.toolbar.setGraphicsEffect(add_frameShadow(5, 0, 0, 0, 0, 0, 100))
        self.lyt_toolbar = QHBoxLayout(self.toolbar)

        # Toolbar Buttons
        buttons = [
            ("mic.png", mic_event),
            ("undo.png", undo_event),
            ("redo.png", redo_event),
            ("save.png", save_event),
            ("export.png", export_event),
            #("z_in.png", zoom_in_event),
            #("z_out.png", zoom_out_event)
        ]

        for icon, function in buttons:
            btn = QPushButton()
            btn.setIcon(get_icon(icon))
            btn.setIconSize(set_iconSize(40, 40))
            btn.clicked.connect(lambda _, f=function: f(self.board_file))
            self.lyt_toolbar.addWidget(btn)

        self.toolbar.setLayout(self.lyt_toolbar)
