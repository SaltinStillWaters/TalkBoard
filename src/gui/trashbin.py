import sys
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QWidget, QFrame, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QSizePolicy
from PyQt5.QtCore import Qt
from res import get_icon, get_pixmap, set_iconSize
from gui.styles import load_stylesheet, add_frameShadow

class UI_TrashWindow(QWidget):
    def __init__(self, window_manager):  # Accept window_manager
        super().__init__()
        self.window_manager = window_manager  # Store window_manager

        self.setWindowTitle("TalkBoard - Trash Bin")
        self.setObjectName("win_title")

        # Load stylesheet
        stylesheet = load_stylesheet("dashboard.qss")
        self.setStyleSheet(stylesheet)

        self.setupUi()

    def setupUi(self):
        self.centralwidget = self
        self.centralwidget.setObjectName("centralwidget")

        self.show_navbar()
        self.show_header()
        self.show_dashboard()

        # Main Layout (Vertical Stack)
        self.main_layout = QVBoxLayout(self.centralwidget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)  
        self.main_layout.setSpacing(0)  

        self.main_layout.addWidget(self.frm_nav)  # Add navbar
        self.main_layout.addWidget(self.frm_header)  # Add Header
        self.main_layout.addWidget(self.frm_trashbin, 1)  

        self.frm_nav.raise_()

        self.frm_trashbin.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.centralwidget.setLayout(self.main_layout)

    def show_navbar(self):
        self.frm_nav = QFrame(self.centralwidget)
        self.frm_nav.setObjectName("frm_nav")
        self.frm_nav.setFixedHeight(65)
        self.frm_nav.setGraphicsEffect(add_frameShadow(15, 0, 0, 0, 0, 0, 100))
        
        self.lyt_navbar = QHBoxLayout(self.frm_nav)
        self.lyt_navbar.setContentsMargins(30, 0, 30, 0)  
        self.lyt_navbar.setSpacing(100)  

        # Logo
        self.nav_software = QFrame(self.frm_nav)
        self.nav_software.setObjectName("nav_software")
        self.nav_software.setFixedHeight(50)

        self.lyt_navSoftware = QHBoxLayout(self.nav_software)

        self.nav_swLogo = QLabel(self.nav_software)
        self.nav_swLogo.setObjectName("nav_swLogo")
        self.nav_swLogo.setPixmap(get_pixmap("Talkboard_Icon.png").scaledToHeight(30, Qt.SmoothTransformation))
        self.nav_swLogo.setScaledContents(False)

        self.nav_swName = QLabel(self.nav_software)    
        self.nav_swName.setObjectName("nav_swName")
        self.nav_swName.setPixmap(get_pixmap("Talkboard_Logo.png").scaledToHeight(30, Qt.SmoothTransformation))
        self.nav_swName.setScaledContents(False)

        self.lyt_navSoftware.addWidget(self.nav_swLogo)
        self.lyt_navSoftware.addWidget(self.nav_swName)
        self.nav_software.setLayout(self.lyt_navSoftware)

        # Search Bar
        self.nav_searchBar = QFrame(self.frm_nav)
        self.nav_searchBar.setObjectName("nav_searchBar")
        self.nav_searchBar.setFixedHeight(40)
        self.nav_searchBar.setGraphicsEffect(add_frameShadow(5, 0, 0, 0, 0, 0, 50))
        self.nav_searchBar.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)

        self.lyt_searchbar = QHBoxLayout(self.nav_searchBar)
        self.lyt_searchbar.setContentsMargins(5, 3, 5, 5)  # Set margins (left, top, right, bottom)
        self.lyt_searchbar.setSpacing(10)  # Space between widgets

        self.nav_searchField = QLineEdit(self.nav_searchBar)
        self.nav_searchField.setObjectName("nav_searchField")
        self.nav_searchField.setFixedHeight(30)

        self.btn_search = QPushButton(self.nav_searchBar)
        self.btn_search.setObjectName("btn_search")
        self.btn_search.setIcon(get_icon("search.png"))
        self.btn_search.setIconSize(set_iconSize(20, 20))
        
        self.lyt_searchbar.addWidget(self.nav_searchField)
        self.lyt_searchbar.addWidget(self.btn_search)
        self.nav_searchBar.setLayout(self.lyt_searchbar)

        # Buttons
        self.nav_buttons = QFrame(self.frm_nav)
        self.nav_buttons.setObjectName("nav_buttons")
        self.nav_buttons.setFixedHeight(65)

        self.lyt_navButtons = QHBoxLayout(self.nav_buttons)

        self.btn_help = QPushButton(self.nav_buttons)
        self.btn_help.setObjectName("btn_help")
        self.btn_help.setIcon(get_icon("help.png"))
        self.btn_help.setIconSize(set_iconSize(25, 25))
        
        self.btn_home = QPushButton(self.nav_buttons)
        self.btn_home.setObjectName("btn_home")
        self.btn_home.setIcon(get_icon("board.png"))
        self.btn_home.setIconSize(set_iconSize(25, 25))
        self.btn_home.clicked.connect(self.window_manager.show_dashboard)  

        self.btn_settings = QPushButton(self.nav_buttons)
        self.btn_settings.setObjectName("btn_settings")
        self.btn_settings.setIcon(get_icon("settings.png"))
        self.btn_settings.setIconSize(set_iconSize(25, 25))
        
        self.lyt_navButtons.addWidget(self.btn_help)
        self.lyt_navButtons.addWidget(self.btn_home)
        self.lyt_navButtons.addWidget(self.btn_settings)
        self.nav_buttons.setLayout(self.lyt_navButtons)

        self.lyt_navbar.addWidget(self.nav_software)
        self.lyt_navbar.addWidget(self.nav_searchBar)
        self.lyt_navbar.addWidget(self.nav_buttons)
        self.frm_nav.setLayout(self.lyt_navbar)

    def show_header(self):
        self.frm_header = QFrame(self)
        self.frm_header.setObjectName("frm_header")
        self.frm_header.setFixedHeight(100)

        # Layout for Header
        self.lyt_header = QVBoxLayout(self.frm_header)
        self.lyt_header.setContentsMargins(50, 0, 50, 5)  # Set margins (left, top, right, bottom)
        self.lyt_header.setSpacing(10)  # Space between widgets

        # Top Row Layout (Buttons + Title)
        self.lyt_hdrContent = QHBoxLayout()
        self.lyt_hdrContent.setContentsMargins(10, 40, 10, 0)
        self.lyt_hdrContent.setSpacing(10)

        self.btn_back = QPushButton(self.frm_header)
        self.btn_back.setObjectName("btn_home")
        self.btn_back.setIcon(get_icon("back.png"))
        self.btn_back.setIconSize(set_iconSize(35, 35))
        self.btn_back.clicked.connect(self.window_manager.show_dashboard)  #  Switch to Dashboard
        self.lyt_hdrContent.addWidget(self.btn_back)

        self.lbl_trashbin = QLabel(self.frm_header)
        self.lbl_trashbin.setObjectName("lbl_header")
        self.lbl_trashbin.setText("Trash Bin")
        self.lbl_trashbin.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)  # Expands dynamically   
        self.lyt_hdrContent.addWidget(self.lbl_trashbin)

        self.btn_sort = QPushButton(self.frm_header)
        self.btn_sort.setObjectName("btn_sort")
        self.btn_sort.setIcon(get_icon("sort.png"))
        self.btn_sort.setIconSize(set_iconSize(30, 30))
        self.lyt_hdrContent.addWidget(self.btn_sort)

        # Add Top Layout to Header Layout
        self.lyt_header.addLayout(self.lyt_hdrContent)

        # **Horizontal Line Below Header**
        self.line_separator = QFrame(self.frm_header)
        self.line_separator.setObjectName("hdr_lineSeparator")
        self.line_separator.setFixedHeight(2)  # Thickness of the line
        self.lyt_header.addWidget(self.line_separator)

        self.frm_header.setLayout(self.lyt_header)

    def show_dashboard(self):
        self.frm_trashbin = QFrame(self)
        self.frm_trashbin.setObjectName("frm_body")

        # Main Layout for Dashboard
        self.lyt_trashbin = QVBoxLayout(self.frm_trashbin)
        self.lyt_trashbin.setContentsMargins(10, 10, 10, 10)  # Add margins
        self.lyt_trashbin.setSpacing(0)

        # Add Spacer to Push Button to Bottom
        self.lyt_trashbin.addStretch()

        self.frm_trashbin.setLayout(self.lyt_trashbin)