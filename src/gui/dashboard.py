from PyQt5.QtWidgets import QMainWindow, QFrame, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QSizePolicy, QMenuBar, QStatusBar 
from PyQt5.QtCore import Qt
from res import get_icon, get_pixmap, set_iconSize
from gui.styles import load_stylesheet, add_frameShadow

class UI_DashboardWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TalkBoard")
        self.setObjectName("win_title")

        # Applying Styles
        gen_stylesheet = load_stylesheet("general.qss")             # Loads the style sheets
        spec_stylesheet = load_stylesheet("mainWin.qss")          # Loads the style sheets
        self.setStyleSheet(gen_stylesheet + "\n" + spec_stylesheet) # Loads the styles

        # For setting up the layouts and elements of the window.
        self.setupUi()

    def setupUi(self):
        self.centralwidget = QWidget(self)
        self.centralwidget.setObjectName("centralwidget") 

        # Main Layout (Vertical Stack)
        self.main_layout = QVBoxLayout(self.centralwidget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)  # Remove margins to use full space
        self.main_layout.setSpacing(0)  # Remove spacing for a cleaner look

        # Draws and displays each section in the window.
        self.show_navbar()
        self.show_header()
        self.show_dashboard()   

        # Add each section into the main layout.
        self.main_layout.addWidget(self.frm_nav)  # Add navbar
        self.main_layout.addWidget(self.frm_header)  # Add Header
        self.main_layout.addWidget(self.frm_dashboard, 1)  # Add Body with expanding policy
         
        # Sets the layout of this window.
        self.centralwidget.setLayout(self.main_layout)
        self.setCentralWidget(self.centralwidget)

        # Menu Bar & Status Bar
        self.menubar = QMenuBar(self)
        self.menubar.setObjectName("menubar")
        self.setMenuBar(self.menubar)

        self.statusbar = QStatusBar(self)
        self.statusbar.setObjectName("statusbar")
        self.setStatusBar(self.statusbar)

    def show_navbar(self):
        # For the Nav Bar section
        self.frm_nav = QFrame(self.centralwidget)
        self.frm_nav.setObjectName("frm_nav")
        self.frm_nav.setFixedHeight(65)
        self.frm_nav.setGraphicsEffect(add_frameShadow(15, 0, 0, 0, 0, 0, 100))
        
        # Layout to allow elements flow responsively in a horizontal manner.
        self.lyt_navbar = QHBoxLayout(self.frm_nav)
        self.lyt_navbar.setContentsMargins(30, 0, 30, 0)  # Set margins (left, top, right, bottom)
        self.lyt_navbar.setSpacing(100)  # Space between widgets

        # --------------------------------------------------------------------------------------
        # Container for the System Name and Logo
        self.nav_software = QFrame(self.frm_nav)
        self.nav_software.setObjectName("nav_software")
        self.nav_software.setFixedHeight(50)

        # Layout for System name and logo
        self.lyt_navSoftware = QHBoxLayout(self.nav_software)

        self.nav_swLogo = QLabel(self.nav_software)
        self.nav_swLogo.setObjectName("nav_swLogo")
            # Sets the image's aspect ratio as it is.
        self.nav_swLogo.setPixmap(get_pixmap("Talkboard_Icon.png").scaledToHeight(30, Qt.SmoothTransformation))
        self.nav_swLogo.setScaledContents(False)

        # The name of the system
        self.nav_swName = QLabel(self.nav_software)    
        self.nav_swName.setObjectName("nav_swName")
            # Sets the image's aspect ratio as it is.
        self.nav_swName.setPixmap(get_pixmap("Talkboard_Logo.png").scaledToHeight(30, Qt.SmoothTransformation))
        self.nav_swName.setScaledContents(False)

        # Adding the elements to the layout
        self.lyt_navSoftware.addWidget(self.nav_swLogo)
        self.lyt_navSoftware.addWidget(self.nav_swName)
        self.nav_software.setLayout(self.lyt_navSoftware)

        # --------------------------------------------------------------------------------------
        # Container for the Search Bar
        self.nav_searchBar = QFrame(self.frm_nav)
        self.nav_searchBar.setObjectName("nav_searchBar")
        self.nav_searchBar.setFixedHeight(40)
        self.nav_searchBar.setGraphicsEffect(add_frameShadow(5, 0, 0, 0, 0, 0, 50))
            # For responsive feature
        self.nav_searchBar.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)

        # Layout for Search Bar
        self.lyt_searchbar = QHBoxLayout(self.nav_searchBar)
        self.lyt_searchbar.setContentsMargins(5, 3, 5, 5)  # Set margins (left, top, right, bottom)
        self.lyt_searchbar.setSpacing(10)  # Space between widgets

        # Input Field
        self.nav_searchField = QLineEdit(self.nav_searchBar)
        self.nav_searchField.setObjectName("nav_searchField")
        self.nav_searchField.setFixedHeight(30)

        # Search Button
        self.btn_search = QPushButton(self.nav_searchBar)
        self.btn_search.setObjectName("btn_search")
        self.btn_search.setIcon(get_icon("search.png"))
        self.btn_search.setIconSize(set_iconSize(20, 20))
        
        # Adding the elements to the layout
        self.lyt_searchbar.addWidget(self.nav_searchField)
        self.lyt_searchbar.addWidget(self.btn_search)
        self.nav_searchBar.setLayout(self.lyt_searchbar)

        # --------------------------------------------------------------------------------------
        # Container for the Basic and Essential Buttons
        self.nav_buttons = QFrame(self.frm_nav)
        self.nav_buttons.setObjectName("nav_buttons")
        self.nav_buttons.setFixedHeight(65)

        # Layout for Buttons
        self.lyt_navButtons = QHBoxLayout(self.nav_buttons)
        self.lyt_navButtons.setContentsMargins(5, 5, 5, 5)  # Set margins (left, top, right, bottom)
        self.lyt_navButtons.setSpacing(5)  # Space between widgets

        # Help Button
        self.btn_help = QPushButton(self.nav_buttons)
        self.btn_help.setObjectName("btn_help")
        self.btn_help.setIcon(get_icon("help.png"))
        self.btn_help.setIconSize(set_iconSize(25, 25))
        
        # Home Button - To Trashbin
        self.btn_trashBin = QPushButton(self.nav_buttons)
        self.btn_trashBin.setObjectName("btn_trashBin")
        self.btn_trashBin.setIcon(get_icon("trash.png"))
        self.btn_trashBin.setIconSize(set_iconSize(25, 25))
        
        # Settings Button
        self.btn_settings = QPushButton(self.nav_buttons)
        self.btn_settings.setObjectName("btn_settings")
        self.btn_settings.setIcon(get_icon("settings.png"))
        self.btn_settings.setIconSize(set_iconSize(25, 25))
        
        # Adding the elements to lyt_navButtons
        self.lyt_navButtons.addWidget(self.btn_help)
        self.lyt_navButtons.addWidget(self.btn_trashBin)
        self.lyt_navButtons.addWidget(self.btn_settings)
        self.nav_buttons.setLayout(self.lyt_navButtons)

        # --------------------------------------------------------------------------------------
        # Adding the elements to lyt_navbar
        # Setting the layouts
        self.lyt_navbar.addWidget(self.nav_software)
        self.lyt_navbar.addWidget(self.nav_searchBar)
        self.lyt_navbar.addWidget(self.nav_buttons)
        self.frm_nav.setLayout(self.lyt_navbar)


    def show_header(self):
        # For the Header Section (Name of the window)
        self.frm_header = QFrame(self.centralwidget)
        self.frm_header.setObjectName("frm_header")
        self.frm_header.setFixedHeight(100)

        # Layout for Header
        self.lyt_header = QVBoxLayout(self.frm_header)
        self.lyt_header.setContentsMargins(50, 0, 50, 5)  # Set margins (left, top, right, bottom)
        self.lyt_header.setSpacing(10)  # Space between widgets

        # Top Row Layout (Buttons + Title)
        # We add another layout to allow a horizontal line to be displayed.
        self.lyt_hdrContent = QHBoxLayout()
        self.lyt_hdrContent.setContentsMargins(10, 40, 10, 0)
        self.lyt_hdrContent.setSpacing(10)

        # Name of the current window - Dashboard
        self.lbl_dashboard = QLabel("Dashboard", self.frm_header)
        self.lbl_dashboard.setObjectName("lbl_header")
        self.lbl_dashboard.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)  # Expands dynamically   
        
        # For Sorting the boards in the trash bin
        self.btn_sort = QPushButton(self.frm_header)
        self.btn_sort.setObjectName("btn_sort")
        self.btn_sort.setIcon(get_icon("sort.png"))
        self.btn_sort.setIconSize(set_iconSize(30, 30))

        # Add Top Layout to Header Layout
        self.lyt_hdrContent.addWidget(self.lbl_dashboard)
        self.lyt_hdrContent.addWidget(self.btn_sort)

        # Horizontal Line Below Header
        self.line_separator = QFrame(self.frm_header)
        self.line_separator.setObjectName("hdr_lineSeparator")
        self.line_separator.setFixedHeight(2)  # Thickness of the line
        
        self.frm_nav.raise_() # Allow the nav bar/section to be placed in front of all.

        # Add Top Layout and the Line Separator to Header Layout
        self.lyt_header.addLayout(self.lyt_hdrContent)
        self.lyt_header.addWidget(self.line_separator)
        self.frm_header.setLayout(self.lyt_header)

    def show_dashboard(self):
        # Dashboard Section
        self.frm_dashboard = QFrame(self.centralwidget)
        self.frm_dashboard.setObjectName("frm_body")
        self.frm_dashboard.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)   

        # Main Layout for Dashboard
        self.lyt_dashboard = QVBoxLayout(self.frm_dashboard)
        self.lyt_dashboard.setContentsMargins(10, 10, 10, 10)  # Add margins
        self.lyt_dashboard.setSpacing(0)

        # Create new board button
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

        self.frm_dashboard.setLayout(self.lyt_dashboard)