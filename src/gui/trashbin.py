from PyQt5.QtWidgets import QWidget, QFrame, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QSizePolicy, QScrollArea
from PyQt5.QtCore import Qt, QRect
from res import get_icon, get_pixmap, set_iconSize
from gui.styles import load_stylesheet, add_frameShadow
from gui.windows.widgets import UI_BoardInstance, FlowLayout
from logic import read_json_files_from

class UI_TrashWindow(QWidget):
    def __init__(self, window_manager):  # Accept window_manager
        super().__init__()
        self.window_manager = window_manager  # Store window_manager

        # For Title Bar
        self.setWindowTitle("TalkBoard - Trash Bin")
        self.setObjectName("win_title")

        # Applying Styles
        gen_stylesheet = load_stylesheet("general.qss")             # Loads the style sheets
        spec_stylesheet = load_stylesheet("mainWin.qss")          # Loads the style sheets
        self.setStyleSheet(gen_stylesheet + "\n" + spec_stylesheet) # Loads the styles

        # For setting up the layouts and elements of the window.
        self.setup_ui()

    def setup_ui(self):
        self.central_widget = self
        self.central_widget.setObjectName("central_widget")

        # Main Layout (Vertical Stack)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)  # Remove margins to use full space
        self.main_layout.setSpacing(0)  # Remove spacing for a cleaner look

        # Draws and displays each section in the window.
        self.show_navbar()
        self.show_header()
        self.show_trashbin()

        # Add each section into the main layout.
        self.main_layout.addWidget(self.frm_nav)  # Add navbar
        self.main_layout.addWidget(self.frm_header)  # Add Header
        self.main_layout.addWidget(self.frm_trashbin, 1)  # Add Trashbin with expanding policy

        # Sets the layout of this window.
        self.central_widget.setLayout(self.main_layout)

    def show_navbar(self):
        # For the Nav Bar section
        self.frm_nav = QFrame(self.central_widget)
        self.frm_nav.setObjectName("frm_nav")
        self.frm_nav.setFixedHeight(65)
            # Adds a shadow for depth effect
        self.frm_nav.setGraphicsEffect(add_frameShadow(15, 0, 0, 0, 0, 0, 100))
        
        # Layout to allow elements flow responsively in a horizontal manner.
        self.lyt_navbar = QHBoxLayout(self.frm_nav)
        self.lyt_navbar.setContentsMargins(30, 0, 30, 0)  # Set margins (left, top, right, bottom)
        self.lyt_navbar.setSpacing(100)  # Space between widgets

        # --------------------------------------------------------------------------------------
        # Nav Bar - Logo Section
        self.nav_software = QFrame(self.frm_nav)
        self.nav_software.setObjectName("nav_software")
        self.nav_software.setFixedHeight(50)

        # Logo Section Layout
        self.lyt_nav_software = QHBoxLayout(self.nav_software)

        # The Icon of the system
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

        # Adding the elements to lyt_nav_software
        self.lyt_nav_software.addWidget(self.nav_sw_logo)
        self.lyt_nav_software.addWidget(self.nav_sw_name)
        self.nav_software.setLayout(self.lyt_nav_software)

        # --------------------------------------------------------------------------------------
        # Nav Bar - Search Bar
        self.nav_search_bar = QFrame(self.frm_nav)
        self.nav_search_bar.setObjectName("nav_search_bar")
        self.nav_search_bar.setFixedHeight(40)
            # Adds a shadow for depth effect
        self.nav_search_bar.setGraphicsEffect(add_frameShadow(5, 0, 0, 0, 0, 0, 50))
            # For responsive feature
        self.nav_search_bar.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)

        # Search Bar Layout
        self.lyt_searchbar = QHBoxLayout(self.nav_search_bar)
        self.lyt_searchbar.setContentsMargins(5, 3, 5, 5)  # Set margins (left, top, right, bottom)
        self.lyt_searchbar.setSpacing(10)  # Space between widgets

        # Input Field
        self.nav_search_field = QLineEdit(self.nav_search_bar)
        self.nav_search_field.setObjectName("nav_search_field")
        self.nav_search_field.setFixedHeight(30)

        # Search Button
        self.btn_search = QPushButton(self.nav_search_bar)
        self.btn_search.setObjectName("btn_search")
        self.btn_search.setIcon(get_icon("search.png"))
        self.btn_search.setIconSize(set_iconSize(20, 20))
        
        # Adding the elements to lyt_searchbar
        self.lyt_searchbar.addWidget(self.nav_search_field)
        self.lyt_searchbar.addWidget(self.btn_search)
        self.nav_search_bar.setLayout(self.lyt_searchbar)

        # --------------------------------------------------------------------------------------
        # Nav Bar Essential Buttons
        self.nav_buttons = QFrame(self.frm_nav)
        self.nav_buttons.setObjectName("nav_buttons")
        self.nav_buttons.setFixedHeight(65)

        # Essential Button Section Layout
        self.lyt_nav_buttons = QHBoxLayout(self.nav_buttons)
        self.lyt_nav_buttons.setContentsMargins(5, 5, 5, 5)  # Set margins (left, top, right, bottom)
        self.lyt_nav_buttons.setSpacing(5)  # Space between widgets

        # Help Button
        self.btn_help = QPushButton(self.nav_buttons)
        self.btn_help.setObjectName("btn_help")
        self.btn_help.setIcon(get_icon("help.png"))
        self.btn_help.setIconSize(set_iconSize(25, 25))
        
        # Home Button - To Dashboard
        self.btn_home = QPushButton(self.nav_buttons)
        self.btn_home.setObjectName("btn_home")
        self.btn_home.setIcon(get_icon("board.png"))
        self.btn_home.setIconSize(set_iconSize(25, 25))
            # Allow to switch back and display the dashboard.
        self.btn_home.clicked.connect(self.window_manager.show_dashboard)  

        # Settings Button
        self.btn_settings = QPushButton(self.nav_buttons)
        self.btn_settings.setObjectName("btn_settings")
        self.btn_settings.setIcon(get_icon("settings.png"))
        self.btn_settings.setIconSize(set_iconSize(25, 25))
        
        # Adding the elements to lyt_nav_buttons
        self.lyt_nav_buttons.addWidget(self.btn_help)
        self.lyt_nav_buttons.addWidget(self.btn_home)
        self.lyt_nav_buttons.addWidget(self.btn_settings)
        self.nav_buttons.setLayout(self.lyt_nav_buttons)

        # --------------------------------------------------------------------------------------
        # Adding the elements to lyt_navbar
        # And sets the overall layout for the navigation bar
        self.lyt_navbar.addWidget(self.nav_software)
        self.lyt_navbar.addWidget(self.nav_search_bar)
        self.lyt_navbar.addWidget(self.nav_buttons)
        self.frm_nav.setLayout(self.lyt_navbar)

    def show_header(self):
        # For the Header Section (Name of the window)
        self.frm_header = QFrame(self)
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

        # Back Button - To Dashboard
        self.btn_back = QPushButton(self.frm_header)
        self.btn_back.setObjectName("btn_home")
        self.btn_back.setIcon(get_icon("back.png"))
        self.btn_back.setIconSize(set_iconSize(35, 35))
            # Allow to switch back and display the dashboard.
        self.btn_back.clicked.connect(self.window_manager.show_dashboard) 
        
        # Name of the current window - Trash Bin
        self.lbl_trashbin = QLabel("Trash Bin", self.frm_header)
        self.lbl_trashbin.setObjectName("lbl_header")
        self.lbl_trashbin.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)  # Expands dynamically   
        
        # For Restoring all the boards in the Trashbin
        self.btn_restore = QPushButton(self.frm_header)
        self.btn_restore.setObjectName("btn_restore")
        self.btn_restore.setIcon(get_icon("undo.png"))
        self.btn_restore.setIconSize(set_iconSize(30, 30))

        # For Deleting all the boards in the Trashbin
        self.btn_delete = QPushButton(self.frm_header)
        self.btn_delete.setObjectName("btn_delete")
        self.btn_delete.setIcon(get_icon("trash.png"))
        self.btn_delete.setIconSize(set_iconSize(30, 30))
        
        # Add each element into the lyt_hdr_content
        self.lyt_hdr_content.addWidget(self.btn_back)
        self.lyt_hdr_content.addWidget(self.lbl_trashbin)
        self.lyt_hdr_content.addWidget(self.btn_restore)
        self.lyt_hdr_content.addWidget(self.btn_delete) 

        # Horizontal Line Below Header
        self.line_separator = QFrame(self.frm_header)
        self.line_separator.setObjectName("hdr_line_separator")
        self.line_separator.setFixedHeight(2)  # Thickness of the line
        
        self.frm_nav.raise_() # Allow the nav bar/section to be placed in front of all.
        
        # Add Top Layout and the Line Separator to Header Layout
        self.lyt_header.addLayout(self.lyt_hdr_content)
        self.lyt_header.addWidget(self.line_separator)
        self.frm_header.setLayout(self.lyt_header)

    def show_trashbin(self):
        # Trashbin Section
        self.frm_trashbin = QFrame(self)
        self.frm_trashbin.setObjectName("frm_body")
        self.frm_trashbin.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # Main Layout for Trashbin
        self.lyt_trashbin = QVBoxLayout(self.frm_trashbin)
        self.lyt_trashbin.setContentsMargins(10, 10, 10, 10)  # Add margins
        self.lyt_trashbin.setSpacing(0)

        # Use FlowLayout for responsiveness
        self.lyt_board_holder = FlowLayout(margin=0, spacing=20)

        # Widget that holds the layout
        self.board_instance_holder = QWidget()
        self.board_instance_holder.setObjectName("board_instance_holder")
        self.board_instance_holder.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        self.board_instance_holder.setLayout(self.lyt_board_holder)

        # Scroll area to hold the board holder
        self.scroll_area = QScrollArea()
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)  # Enable vertical scrolling
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setWidget(self.board_instance_holder)

        self.lyt_board_holder.addWidget(self.scroll_area)
        self.frm_trashbin.setLayout(self.lyt_trashbin)

        # Add the dashboard frame to the main layout
        self.main_layout.addWidget(self.frm_trashbin, 1)

        # Add board widgets
        self.add_boards()

        self.board_instance_holder.updateGeometry()
        self.board_instance_holder.adjustSize()
        self.scroll_area.viewport().update()

        # Sets the layout for the Trash Bin Section
        self.scroll_area.viewport().installEventFilter(self)
        self.board_instance_holder.updateGeometry()
        self.adjust_holder_height()

    def add_boards(self):
        result = read_json_files_from('deleted_files')
        cnt = 1
        for item in result:
            board = UI_BoardInstance('trashbin', item, f'board {cnt}')
            board.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)  # Allow horizontal expansion
            self.lyt_dashboard.addWidget(board)
            
            cnt = cnt + 1

    def adjust_holder_height(self):
        width = self.scroll_area.viewport().width()
        height = self.lyt_dashboard.heightForWidth(width)
        self.board_instance_holder.setMinimumHeight(height)
        self.board_instance_holder.setMaximumHeight(height)