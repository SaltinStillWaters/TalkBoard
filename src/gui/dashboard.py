from PyQt5.QtWidgets import QMainWindow, QFrame, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QSizePolicy, QMenuBar, QStatusBar 
from PyQt5.QtCore import Qt
from res import get_icon, get_pixmap, set_iconSize
from gui.styles import load_stylesheet, add_frameShadow
from gui.board import UI_BoardWindow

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
        self.setup_ui()

    def setup_ui(self):
        self.central_widget = QWidget(self)
        self.central_widget.setObjectName("central_widget") 

        # Main Layout (Vertical Stack)
        self.main_layout = QVBoxLayout(self.central_widget)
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
        self.central_widget.setLayout(self.main_layout)
        self.setCentralWidget(self.central_widget)

        # Menu Bar & Status Bar
        self.menubar = QMenuBar(self)
        self.menubar.setObjectName("menubar")
        self.setMenuBar(self.menubar)

        self.statusbar = QStatusBar(self)
        self.statusbar.setObjectName("statusbar")
        self.setStatusBar(self.statusbar)

    def show_navbar(self):
        # For the Nav Bar section
        self.frm_nav = QFrame(self.central_widget)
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
        self.lyt_nav_software = QHBoxLayout(self.nav_software)

        self.nav_sw_logo = QLabel(self.nav_software)
        self.nav_sw_logo.setObjectName("nav_sw_logo")
            # Sets the image's aspect ratio as it is.
        self.nav_sw_logo.setPixmap(get_pixmap("Talkboard_Icon.png").scaledToHeight(30, Qt.SmoothTransformation))
        self.nav_sw_logo.setScaledContents(False)

        # The name of the system
        self.nav_sw_name = QLabel(self.nav_software)    
        self.nav_sw_name.setObjectName("nav_sw_name")
            # Sets the image's aspect ratio as it is.
        self.nav_sw_name.setPixmap(get_pixmap("Talkboard_Logo.png").scaledToHeight(30, Qt.SmoothTransformation))
        self.nav_sw_name.setScaledContents(False)

        # Adding the elements to the layout
        self.lyt_nav_software.addWidget(self.nav_sw_logo)
        self.lyt_nav_software.addWidget(self.nav_sw_name)
        self.nav_software.setLayout(self.lyt_nav_software)

        # --------------------------------------------------------------------------------------
        # Container for the Search Bar
        self.nav_search_bar = QFrame(self.frm_nav)
        self.nav_search_bar.setObjectName("nav_search_bar")
        self.nav_search_bar.setFixedHeight(40)
        self.nav_search_bar.setGraphicsEffect(add_frameShadow(5, 0, 0, 0, 0, 0, 50))
            # For responsive feature
        self.nav_search_bar.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)

        # Layout for Search Bar
        self.lyt_search_bar = QHBoxLayout(self.nav_search_bar)
        self.lyt_search_bar.setContentsMargins(5, 3, 5, 5)  # Set margins (left, top, right, bottom)
        self.lyt_search_bar.setSpacing(10)  # Space between widgets

        # Input Field
        self.nav_search_field = QLineEdit(self.nav_search_bar)
        self.nav_search_field.setObjectName("nav_search_field")
        self.nav_search_field.setFixedHeight(30)

        # Search Button
        self.btn_search = QPushButton(self.nav_search_bar)
        self.btn_search.setObjectName("btn_search")
        self.btn_search.setIcon(get_icon("search.png"))
        self.btn_search.setIconSize(set_iconSize(20, 20))
        
        # Adding the elements to the layout
        self.lyt_search_bar.addWidget(self.nav_search_field)
        self.lyt_search_bar.addWidget(self.btn_search)
        self.nav_search_bar.setLayout(self.lyt_search_bar)

        # --------------------------------------------------------------------------------------
        # Container for the Basic and Essential Buttons
        self.nav_buttons = QFrame(self.frm_nav)
        self.nav_buttons.setObjectName("nav_buttons")
        self.nav_buttons.setFixedHeight(65)

        # Layout for Buttons
        self.lyt_nav_buttons = QHBoxLayout(self.nav_buttons)
        self.lyt_nav_buttons.setContentsMargins(5, 5, 5, 5)  # Set margins (left, top, right, bottom)
        self.lyt_nav_buttons.setSpacing(5)  # Space between widgets

        # Help Button
        self.btn_help = QPushButton(self.nav_buttons)
        self.btn_help.setObjectName("btn_help")
        self.btn_help.setIcon(get_icon("help.png"))
        self.btn_help.setIconSize(set_iconSize(25, 25))
        
        # Home Button - To Trashbin
        self.btn_trash_bin = QPushButton(self.nav_buttons)
        self.btn_trash_bin.setObjectName("btn_trash_bin")
        self.btn_trash_bin.setIcon(get_icon("trash.png"))
        self.btn_trash_bin.setIconSize(set_iconSize(25, 25))
        
        # Settings Button
        self.btn_settings = QPushButton(self.nav_buttons)
        self.btn_settings.setObjectName("btn_settings")
        self.btn_settings.setIcon(get_icon("settings.png"))
        self.btn_settings.setIconSize(set_iconSize(25, 25))
        
        # Adding the elements to lyt_navButtons
        self.lyt_nav_buttons.addWidget(self.btn_help)
        self.lyt_nav_buttons.addWidget(self.btn_trash_bin)
        self.lyt_nav_buttons.addWidget(self.btn_settings)
        self.nav_buttons.setLayout(self.lyt_nav_buttons)

        # --------------------------------------------------------------------------------------
        # Adding the elements to lyt_navbar
        # Setting the layouts
        self.lyt_navbar.addWidget(self.nav_software)
        self.lyt_navbar.addWidget(self.nav_search_bar)
        self.lyt_navbar.addWidget(self.nav_buttons)
        self.frm_nav.setLayout(self.lyt_navbar)


    def show_header(self):
        # For the Header Section (Name of the window)
        self.frm_header = QFrame(self.central_widget)
        self.frm_header.setObjectName("frm_header")
        self.frm_header.setFixedHeight(100)

        # Layout for Header
        self.lyt_header = QVBoxLayout(self.frm_header)
        self.lyt_header.setContentsMargins(50, 0, 50, 5)  # Set margins (left, top, right, bottom)
        self.lyt_header.setSpacing(10)  # Space between widgets

        # Top Row Layout (Buttons + Title)
        # We add another layout to allow a horizontal line to be displayed.
        self.lyt_hdr_content = QHBoxLayout()
        self.lyt_hdr_content.setContentsMargins(10, 40, 10, 0)
        self.lyt_hdr_content.setSpacing(10)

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
        self.lyt_hdr_content.addWidget(self.lbl_dashboard)
        self.lyt_hdr_content.addWidget(self.btn_sort)

        # Horizontal Line Below Header
        self.line_separator = QFrame(self.frm_header)
        self.line_separator.setObjectName("hdr_line_separator")
        self.line_separator.setFixedHeight(2)  # Thickness of the line
        
        self.frm_nav.raise_() # Allow the nav bar/section to be placed in front of all.

        # Add Top Layout and the Line Separator to Header Layout
        self.lyt_header.addLayout(self.lyt_hdr_content)
        self.lyt_header.addWidget(self.line_separator)
        self.frm_header.setLayout(self.lyt_header)

    def show_dashboard(self):
        # Dashboard Section
        self.frm_dashboard = QFrame(self.central_widget)
        self.frm_dashboard.setObjectName("frm_body")
        self.frm_dashboard.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)   

        # Main Layout for Dashboard
        self.lyt_dashboard = QVBoxLayout(self.frm_dashboard)
        self.lyt_dashboard.setContentsMargins(10, 10, 10, 10)  # Add margins
        self.lyt_dashboard.setSpacing(0)

        # Create new board button
        self.btn_create_board = QPushButton(self.frm_dashboard)
        self.btn_create_board.setObjectName("btn_create_board")
        self.btn_create_board.setIcon(get_icon("create.png"))
        self.btn_create_board.setIconSize(set_iconSize(60, 60))

        # Create a Horizontal Layout to Align the Button to the Right
        self.lyt_button = QHBoxLayout()
        self.lyt_button.addStretch()  # Push button to the right
        self.lyt_button.addWidget(self.btn_create_board)

        self.add_boards()

        # Add Spacer to Push Button to Bottom
        self.lyt_dashboard.addStretch()
        self.lyt_dashboard.addLayout(self.lyt_button)

        

        self.frm_dashboard.setLayout(self.lyt_dashboard)

    def add_boards(self):
        self.create_board_instance()
        self.lyt_dashboard.setContentsMargins(50, 20, 50, 30)
        self.lyt_dashboard.addWidget(self.wid_board_instance)

    def create_board_instance(self):
        board_title = "Untitled Board"
        self.wid_board_instance = QWidget(self)
        # self.wid_board_instance.setGeometry(70, 180, 200, 300)
        self.wid_board_instance.setObjectName("wid_board_instance")
        self.wid_board_instance.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
            # Adds a shadow for depth effect
        self.wid_board_instance.setGraphicsEffect(add_frameShadow(15, 0, 0, 0, 113, 45, 100))
        self.wid_board_instance.setCursor(Qt.PointingHandCursor)  # Change cursor to indicate clickability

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