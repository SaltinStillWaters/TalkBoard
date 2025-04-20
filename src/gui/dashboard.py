from PyQt5.QtWidgets import QMainWindow, QFrame, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QSizePolicy, QMenuBar, QStatusBar, QScrollArea 
from PyQt5.QtCore import Qt
from res import get_icon, get_pixmap, set_iconSize
from gui.styles import load_stylesheet, add_frameShadow
from gui.board import UI_BoardWindow
from gui.windows.widgets import UI_BoardInstance, FlowLayout
from logic import read_json_files_from

class UI_DashboardWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TalkBoard")
        self.setObjectName("win_title")

        # Applying Styles
        gen_stylesheet = load_stylesheet("general.qss")             # Loads the style sheets
        spec_stylesheet = load_stylesheet("mainWin.qss")          # Loads the style sheets
        board_stylesheet = load_stylesheet("board_instance.qss")            # Loads the style sheets
        self.setStyleSheet(gen_stylesheet + "\n" + spec_stylesheet + "\n" + board_stylesheet) # Loads the styles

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

        # # Menu Bar & Status Bar
        # self.menubar = QMenuBar(self)
        # self.menubar.setObjectName("menubar")
        # self.setMenuBar(self.menubar)

        # self.statusbar = QStatusBar(self)
        # self.statusbar.setObjectName("statusbar")
        # self.setStatusBar(self.statusbar)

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
        self.frm_dashboard = QFrame(self.central_widget)
        self.frm_dashboard.setObjectName("frm_body")
        self.frm_dashboard.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # Main layout
        self.main_dash_layout = QVBoxLayout(self.frm_dashboard)
        self.main_dash_layout.setContentsMargins(50, 0, 50, 20)
        self.main_dash_layout.setSpacing(0)

        # Use FlowLayout for responsiveness
        self.lyt_dashboard = FlowLayout(margin=0, spacing=20)

        # Widget that holds the layout
        self.board_instance_holder = QWidget()
        self.board_instance_holder.setObjectName("board_instance_holder")
        self.board_instance_holder.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        self.board_instance_holder.setLayout(self.lyt_dashboard)

        # Scroll area to hold the board holder
        self.scroll_area = QScrollArea()
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)  # Enable vertical scrolling
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setWidget(self.board_instance_holder)

        self.main_dash_layout.addWidget(self.scroll_area)
        self.frm_dashboard.setLayout(self.main_dash_layout)

        # Add the dashboard frame to the main layout
        self.main_layout.addWidget(self.frm_dashboard, 1)

        # Add board widgets
        self.add_boards()

        self.board_instance_holder.updateGeometry()
        self.board_instance_holder.adjustSize()
        self.scroll_area.viewport().update()

        # Floating create board button
        self.btn_create_board = QPushButton(self.frm_dashboard)
        self.btn_create_board.setObjectName("btn_create_board")
        self.btn_create_board.setIcon(get_icon("create.png"))
        self.btn_create_board.setIconSize(set_iconSize(60, 60))
        self.btn_create_board.setFixedSize(80, 80)
        self.btn_create_board.setGraphicsEffect(add_frameShadow(15, 0, 0, 0, 0, 0, 200))
        self.btn_create_board.raise_()

        # Initial position
        self.position_create_button()

        # Reposition on resize
        self.frm_dashboard.installEventFilter(self)
        self.scroll_area.viewport().installEventFilter(self)
        self.board_instance_holder.updateGeometry()
        self.adjust_holder_height()

    def add_boards(self):
        result = read_json_files_from('saved_files')
        cnt = 1
        for item in result:
            board = UI_BoardInstance('dashboard', item, f'board {cnt}')
            board.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)  # Allow horizontal expansion
            self.lyt_dashboard.addWidget(board)
            
            cnt = cnt + 1

    def eventFilter(self, source, event):
        if source == self.frm_dashboard and event.type() == event.Resize:
            self.position_create_button()
        elif source == self.scroll_area.viewport() and event.type() == event.Resize:
            self.adjust_holder_height()
        return super().eventFilter(source, event)

    def position_create_button(self):
        # Safely calculate button position
        margin = 50
        x = self.frm_dashboard.width() - self.btn_create_board.width() - margin - 25
        y = self.frm_dashboard.height() - self.btn_create_board.height() - margin
        self.btn_create_board.move(x, y)

    def adjust_holder_height(self):
        width = self.scroll_area.viewport().width()
        height = self.lyt_dashboard.heightForWidth(width)
        self.board_instance_holder.setMinimumHeight(height)
        self.board_instance_holder.setMaximumHeight(height)