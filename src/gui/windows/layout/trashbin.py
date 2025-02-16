import sys
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QWidget, QFrame, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QSizePolicy, QGraphicsDropShadowEffect
from PyQt5.QtGui import QColor
from PyQt5.QtCore import Qt
from res import get_icon, get_pixmap, set_iconSize
from gui.styles import load_stylesheet

class UI_TrashWindow(QWidget):
    def __init__(self, window_manager):  # Accept window_manager
        super().__init__()
        self.window_manager = window_manager  # Store window_manager

        self.setWindowTitle("TalkBoard")
        self.setObjectName("win_title")

        # Load stylesheet
        stylesheet = load_stylesheet("dashboard.qss")
        self.setStyleSheet(stylesheet)

        self.setupUi()

    def setupUi(self):
        self.show_navbar()
        self.show_header()
        self.show_dashboard()

        # Main Layout (Vertical Stack)
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)  
        self.main_layout.setSpacing(0)  

        self.main_layout.addWidget(self.frm_nav)  # Add navbar
        self.main_layout.addWidget(self.frm_header)  # Add Header
        self.main_layout.addWidget(self.frm_trashbin, 1)  

        self.frm_trashbin.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.centralwidget.setLayout(self.main_layout)

    def show_navbar(self):
        self.frm_nav = QFrame(self)
        self.frm_nav.setObjectName("frm_nav")
        self.frm_nav.setFixedHeight(65)
        self.frm_nav.setGraphicsEffect(self.add_frameShadow(15, 0, 0, 0, 0, 0, 100))
        
        self.lyt_navbar = QHBoxLayout(self.frm_nav)
        self.lyt_navbar.setContentsMargins(30, 0, 30, 0)  
        self.lyt_navbar.setSpacing(100)  

        # Logo
        self.nav_software = QFrame(self.frm_nav)
        self.nav_software.setObjectName("nav_software")
        self.nav_software.setFixedHeight(50)

        self.lyt_navSoftware = QHBoxLayout(self.nav_software)

        self.nav_swLogo = QLabel(self.nav_software)
        self.nav_swLogo.setPixmap(get_pixmap("Talkboard_Icon.png").scaledToHeight(30, Qt.SmoothTransformation))

        self.nav_swName = QLabel(self.nav_software)    
        self.nav_swName.setPixmap(get_pixmap("Talkboard_Logo.png").scaledToHeight(30, Qt.SmoothTransformation))

        self.lyt_navSoftware.addWidget(self.nav_swLogo)
        self.lyt_navSoftware.addWidget(self.nav_swName)
        self.nav_software.setLayout(self.lyt_navSoftware)

        # Search Bar
        self.nav_searchBar = QFrame(self.frm_nav)
        self.nav_searchBar.setObjectName("nav_searchBar")
        self.nav_searchBar.setFixedHeight(40)
        self.nav_searchBar.setGraphicsEffect(self.add_frameShadow(5, 0, 0, 0, 0, 0, 50))

        self.lyt_searchbar = QHBoxLayout(self.nav_searchBar)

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
        self.btn_home.clicked.connect(self.window_manager.show_dashboard)  #  Switch to Dashboard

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
        self.frm_header.setFixedHeight(120)

        # Layout for Header
        self.lyt_header = QHBoxLayout(self.frm_header)
        self.lyt_header.setContentsMargins(5, 35, 5, 5)  # Set margins (left, top, right, bottom)
        self.lyt_header.setSpacing(10)  # Space between widgets

        self.lbl_dashboard = QLabel(self.frm_header)
        self.lbl_dashboard.setObjectName("lbl_dashboard")
        self.lbl_dashboard.setText("Dashboard")
        self.lbl_dashboard.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)  # Expands dynamically   
        self.lyt_header.addWidget(self.lbl_dashboard)

        self.btn_sort = QPushButton(self.frm_header)
        self.btn_sort.setObjectName("btn_sort")
        self.btn_sort.setIcon(get_icon("sort.png"))
        self.btn_sort.setIconSize(set_iconSize(30, 30))
        self.lyt_header.addWidget(self.btn_sort)

        self.frm_header.setLayout(self.lyt_header)

    def show_dashboard(self):
        self.frm_dashboard = QFrame(self)
        self.frm_dashboard.setObjectName("frm_dashboard")

        # Main Layout for Dashboard
        self.lyt_dashboard = QVBoxLayout(self.frm_dashboard)
        self.lyt_dashboard.setContentsMargins(10, 10, 10, 10)  # Add margins
        self.lyt_dashboard.setSpacing(0)

        self.btn_createBoard = QPushButton(self.frm_dashboard)
        self.btn_createBoard.setObjectName("btn_createBoard")
        self.btn_createBoard.setIcon(get_icon("create.png"))
        self.btn_createBoard.setIconSize(set_iconSize(60, 60))
        

        # Create a Horizontal Layout to Align the Button to the Right
        self.lyt_button = QHBoxLayout()
        self.lyt_button.addStretch()  # Push button to the right
        self.lyt_button.addWidget(self.btn_createBoard)

        # Add Spacer to Push Button to Bottom
        self.lyt_dashboard.addStretch()
        self.lyt_dashboard.addLayout(self.lyt_button)

        self.frm_trashbin.setLayout(self.lyt_dashboard)

    def add_frameShadow(self, radius, xOff, yOff, r, g, b, a):
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(radius)
        shadow.setOffset(xOff, yOff)
        shadow.setColor(QColor(r, g, b, a))
        return shadow
