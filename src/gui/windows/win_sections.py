from rapidfuzz import process
from PyQt5.QtWidgets import QMainWindow, QFrame, QWidget, QLabel, QLineEdit, QVBoxLayout, QHBoxLayout, QSizePolicy, QScrollArea
from PyQt5.QtCore import Qt
from res import get_pixmap
from logic import read_json_files_from, restore_all_json_files, delete_all_json_files
from logic.json_functions import update_json_file
from gui.styles import load_stylesheet, add_frameShadow
from gui.windows.widgets import BoardInstance, FlowLayout, ExpandingButton, SortButton, HoverButton, CustomMessageDialog, CreateButton
from gui.windows.win_help import HelpWindow


class UI_SectionWindow(QMainWindow):
    def __init__(self, section, sort_mode, window_manager):
        super().__init__()

        # Initializing global arguments
        self.section = section
        self.window_manager = window_manager
        self.help_center = None

        if (self.section == 'Dashboard'):
            window_name = 'TalkBoard'
        elif (self.section == 'Trashbin'):
            window_name = 'TalkBoard - Trashbin'

        # Setting the attributes of the window
        self.setWindowTitle(window_name)
        self.setObjectName("win_title")

        # This is for smooth displaying of boards
        self.sort_mode = sort_mode # For sort
        self.board_instances = [] # For highlighting boards

        # For setting up the layouts and elements of the window.
        self.setup_ui()

        # Applying Styles
        gen_stylesheet = load_stylesheet("general.qss")             # Loads the style sheets
        spec_stylesheet = load_stylesheet("mainWin.qss")          # Loads the style sheets
        board_stylesheet = load_stylesheet("board_instance.qss")            # Loads the style sheets
        self.setStyleSheet(gen_stylesheet + "\n" + spec_stylesheet + "\n" + board_stylesheet) # Loads the styles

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
        self.show_contents()   

        # Add each section into the main layout.
        self.main_layout.addWidget(self.frm_nav)  # Add navbar
        self.main_layout.addWidget(self.frm_header)  # Add Header
        self.main_layout.addWidget(self.frm_body, 1)  # Add Body with expanding policy
         
        # Sets the layout of this window.
        self.central_widget.setLayout(self.main_layout)
        self.setCentralWidget(self.central_widget)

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
        # Container for the System Name and Logo
        self.nav_software = QFrame(self.frm_nav)
        self.nav_software.setObjectName("nav_software")
        self.nav_software.setFixedHeight(50)

        # Logo Section Layout
        self.lyt_nav_software = QHBoxLayout(self.nav_software)

        # The Icon of the system
        self.nav_sw_logo = QLabel(self.nav_software)
        self.nav_sw_logo.setObjectName("nav_sw_logo")
            # Sets the image's aspect ratio as it is.
        self.nav_sw_logo.setPixmap(get_pixmap("Talkboard_Icon3.png").scaledToHeight(30, Qt.SmoothTransformation))
        self.nav_sw_logo.setScaledContents(False)

        # The name of the system
        self.nav_sw_name = QLabel(self.nav_software)    
        self.nav_sw_name.setObjectName("nav_sw_name")
            # Sets the image's aspect ratio as it is.
        self.nav_sw_name.setPixmap(get_pixmap("Talkboard_Logo2.png").scaledToHeight(30, Qt.SmoothTransformation))
        self.nav_sw_name.setScaledContents(False)

        # Adding the elements to the layout
        self.lyt_nav_software.addWidget(self.nav_sw_logo)
        self.lyt_nav_software.addWidget(self.nav_sw_name)
        self.nav_software.setLayout(self.lyt_nav_software)

        # --------------------------------------------------------------------------------------
        # Nav Bar - Search Bar
        # Container for the Search Bar
        self.nav_search_bar = QFrame(self.frm_nav)
        self.nav_search_bar.setObjectName("nav_search_bar")
        self.nav_search_bar.setFixedHeight(40)
            # Adds a shadow for depth effect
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
        self.nav_search_field.textChanged.connect(self.refresh_boards)

        # Search Button
        self.btn_search = HoverButton("search", "search.png", 20)
        
        # Adding the elements to the layout
        self.lyt_search_bar.addWidget(self.nav_search_field)
        self.lyt_search_bar.addWidget(self.btn_search)
        self.nav_search_bar.setLayout(self.lyt_search_bar)

        # --------------------------------------------------------------------------------------
        # Nav Bar - Essential Buttons
        # Container for the Basic and Essential Buttons
        self.nav_buttons = QFrame(self.frm_nav)
        self.nav_buttons.setObjectName("nav_buttons")
        self.nav_buttons.setFixedHeight(65)

        # Layout for Buttons
        self.lyt_nav_buttons = QHBoxLayout(self.nav_buttons)
        self.lyt_nav_buttons.setContentsMargins(5, 5, 5, 5)  # Set margins (left, top, right, bottom)
        self.lyt_nav_buttons.setSpacing(5)  # Space between widgets

        # Help Button
        self.btn_help = ExpandingButton("btn_help", "help2.png", "Help")
        self.btn_help.clicked.connect(self.show_help_window)
        
        # Home Button - For Switching section
        if (self.section == 'Dashboard'):
            # Home Button - To Trashbin
            self.btn_switch_window = ExpandingButton("btn_trash_bin", "trash2.png", "Go to Trashbin")
        else:
            # Home Button - To Dashboard
            self.btn_switch_window = ExpandingButton("btn_dashboard", "board2.png", "Go to Dashboard")
        self.btn_switch_window.clicked.connect(self.switch_window)
        
        # Adding the elements to lyt_navButtons
        # self.lyt_nav_buttons.addWidget(self.btn_help)
        self.lyt_nav_buttons.addWidget(self.btn_help)
        self.lyt_nav_buttons.addWidget(self.btn_switch_window)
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

        if (self.section == 'Trashbin'):
            # Back Button - To Dashboard
            self.btn_back = HoverButton("home", "back.png", 35)
            self.btn_back.clicked.connect(self.switch_window) 

        # Name of the current window - Dashboard
        self.lbl_section = QLabel(self.section, self.frm_header)
        self.lbl_section.setObjectName("lbl_header")
        self.lbl_section.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)  # Expands dynamically   
        
        # Creates a sort button
        self.btn_sort = SortButton(self.sort_mode)
        self.btn_sort.sort_changed.connect(self.on_sort_changed)
        
        if (self.section == 'Dashboard'):
            # Add Top Layout to Header Layout
            self.lyt_hdr_content.addWidget(self.lbl_section)
            self.lyt_hdr_content.addWidget(self.btn_sort)
        else:
             # For Restoring all the boards in the Trashbin
            self.btn_restore = ExpandingButton("btn_restore", "undo.png", "Restore All", 30)
            self.btn_restore.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                }
                QPushButton:hover {
                    background-color: #13714c;
                    color: white;
                }
            """)
            self.btn_restore.clicked.connect(self.restore_all_boards)

            # For Deleting all the boards in the Trashbin
            self.btn_delete = ExpandingButton("btn_delete", "trash.png", "Delete All", 30)
            self.btn_delete.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                }
                QPushButton:hover {
                    background-color: #13714c;
                    color: white;
                }
            """)
            self.btn_restore.setObjectName('btn_delete')
            self.btn_delete.clicked.connect(self.delete_all_boards)

            # Add each element into the lyt_hdr_content
            self.lyt_hdr_content.addWidget(self.btn_back)
            self.lyt_hdr_content.addWidget(self.lbl_section)
            self.lyt_hdr_content.addWidget(self.btn_sort)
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

    def show_contents(self):
        self.frm_body = QFrame(self.central_widget)
        self.frm_body.setObjectName("frm_body")
        self.frm_body.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # Main layout
        self.lyt_body = QVBoxLayout(self.frm_body)
        self.lyt_body.setContentsMargins(50, 0, 50, 20)
        self.lyt_body.setSpacing(0)

        # Use FlowLayout for responsiveness
        self.lyt_content = FlowLayout(margin=0, spacing=20)

        # Widget that holds the layout
        self.board_instance_holder = QWidget()
        self.board_instance_holder.setObjectName("board_instance_holder")
        self.board_instance_holder.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        self.board_instance_holder.setLayout(self.lyt_content)

        # Scroll area to hold the board holder
        self.scroll_area = QScrollArea()
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)  # Enable vertical scrolling
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setWidget(self.board_instance_holder)

        self.lyt_body.addWidget(self.scroll_area)
        self.frm_body.setLayout(self.lyt_body)

        # Add the dashboard frame to the main layout
        self.main_layout.addWidget(self.frm_body, 1)

        # Add board widgets
        self.add_boards()

        self.board_instance_holder.updateGeometry()
        self.board_instance_holder.adjustSize()
        self.scroll_area.viewport().update()

        self.scroll_area.viewport().installEventFilter(self)
        self.board_instance_holder.updateGeometry()
        self.adjust_holder_height()


    # --------------------------------------------------------------------------------------
    # Overriding Functions
    def eventFilter(self, source, event):
        if source == self.scroll_area.viewport() and event.type() == event.Resize:
            self.adjust_holder_height()
        return super().eventFilter(source, event)


    # --------------------------------------------------------------------------------------
    # Functions for opening the board
    def open_new_board(self):
        self.window_manager.open_board(None, False)

    def switch_window(self):
        if self.section == 'Dashboard':
            self.window_manager.show_trashbin()
        else:
            self.window_manager.show_dashboard()


    # --------------------------------------------------------------------------------------
    # Functions for displaying boards
    def adjust_holder_height(self):
        width = self.scroll_area.viewport().width()
        height = self.lyt_content.heightForWidth(width)
        self.board_instance_holder.setMinimumHeight(height)
        self.board_instance_holder.setMaximumHeight(height)
        self.board_instance_holder.adjustSize()
    
    def on_sort_changed(self, sort_by, sort_order):
        self.sort_mode = f"{sort_by.lower().replace(' ', '_')}_{sort_order.lower()}"
        update_json_file('preferences', f'{self.section.lower()}_sort_mode', self.sort_mode)
        print(f"Sort mode set to: {self.sort_mode}")  # Debug print
        self.refresh_boards()

    def refresh_boards(self):
        # Clear current widgets from the layout
        self.clear_board_widgets()

        # Re-add boards with the current sort mode
        self.add_boards()

        # Update layout
        self.board_instance_holder.updateGeometry()
        self.board_instance_holder.adjustSize()
        self.scroll_area.viewport().update()

    def clear_board_widgets(self):
        # Reset selected board (or any other stored reference)
        self.selected_board = None
        if hasattr(self, 'create_btn'):
            self.create_btn.setParent(None)
            self.create_btn.deleteLater() 

        # Disconnects any signal from the board instances and removes them into the layout.
        for board in self.board_instances:
            try:
                board.board_selected.disconnect()
                board.board_modifications.disconnect()
            except TypeError:
                # Signals were already disconnected or not connected
                pass
            board.setParent(None)         # Detach from layout
            board.deleteLater()           # Mark for deletion
        self.board_instances.clear()      # Clear internal reference list

    def add_boards(self):
        # Retrieves all the boards existing
        folder = 'saved_files' if self.section == 'Dashboard' else 'deleted_files'
        board_data = read_json_files_from(folder)

        search_text = self.nav_search_field.text().strip()
        if search_text not in (None, '', ' '):
            sorted_data = self.filter_files_by_name(board_data, search_text)
        else:
            sorted_data = self.sort_board_data(board_data)
        
        if self.section == 'Dashboard':
            self.create_btn = CreateButton(self.window_manager, self.section)
            self.lyt_content.addWidget(self.create_btn)

        # Create and add board widgets
        for data in sorted_data:
            board = BoardInstance(self.window_manager, self.section, data)
            board.board_selected.connect(self.handle_board_selected)
            board.board_modifications.connect(self.refresh_boards)
            self.lyt_content.addWidget(board)
            self.board_instances.append(board)
            
    def sort_board_data(self, board_data):
        sorted_data = board_data  # Unsorted dictionary of board data

        # Sorts the dictionary based on the sort mode.
        if hasattr(self, 'sort_mode'):
            if self.sort_mode == 'alphabetical_ascending':
                sorted_data = sorted(board_data, key=lambda b: b['filename'].lower())
            elif self.sort_mode == 'alphabetical_descending':
                sorted_data = sorted(board_data, key=lambda b: b['filename'].lower(), reverse=True)
            elif self.sort_mode == 'date_created_ascending':
                sorted_data = sorted(board_data, key=lambda b: b['date_created'])
            elif self.sort_mode == 'date_created_descending':
                sorted_data = sorted(board_data, key=lambda b: b['date_created'], reverse=True)
            elif self.sort_mode == 'date_modified_ascending':
                sorted_data = sorted(board_data, key=lambda b: b['date_modified'])
            elif self.sort_mode == 'date_modified_descending':
                sorted_data = sorted(board_data, key=lambda b: b['date_modified'], reverse=True)

        sort_mode = self.sort_mode if (self.sort_mode != None) else "default mode"

        print(f"{self.section} : Boards has been sorted in a {sort_mode}.")  # Confirms that the dictionary has been sorted.
        return sorted_data
    
    def restore_all_boards(self):
        # Show a confirmation dialog asking the user if they want to restore all boards from the Trashbin
        reply = CustomMessageDialog.question(
            self,
            'Restore All Boards',
            "Do you want to restore all boards in the Trashbin to the Dashboard?",
        )

        if reply:
            try:
                # Attempt to restore all JSON files from 'deleted_files' to 'saved_files'
                restore_all_json_files("deleted_files", "saved_files")
                print("All boards restored to Dashboard.")
                self.refresh_boards()  # Refresh the board display after restoration
            except Exception as e:
                # Display an error message if restoration fails
                CustomMessageDialog.critical(self, 'Error', f"Failed to restore all boards: {str(e)}")

    def delete_all_boards(self):
        # Show a confirmation dialog asking the user if they want to permanently delete all boards in the Trashbin
        reply = CustomMessageDialog.question(
            self,
            'Delete All Boards',
            "Are you sure you want to permanently delete all boards in the Trashbin?"
        )
        print(reply)

        if reply:
            try:
                # Attempt to delete all JSON files from 'deleted_files'
                delete_all_json_files("deleted_files")
                print("All boards permanently deleted.")
                self.refresh_boards()  # Refresh the board display after deletion
            except Exception as e:
                # Display an error message if deletion fails
                CustomMessageDialog.critical(self, 'Error', f"Failed to delete all boards: {str(e)}")
        
    def handle_board_selected(self, selected_board):
        # Deselect all other boards except the one currently selected
        for board in self.board_instances:
            if board != selected_board:
                board.deselect()

    def filter_files_by_name(self, files, search_text, threshold = 70):
        if not search_text:
            return files
        
        names = [file['filename'].lower() for file in files]
        search_text = search_text.lower()
        
        matches = process.extract(search_text, names, limit=None)
        
        result = [files[match[2]] for match in matches if match[1] >= threshold]
        
        if len(result) < 3:
            result = [files[match[2]] for match in matches[:3]]
        
        return result
    
    def show_help_window(self):
        if self.help_center is None:
            self.help_center = HelpWindow(self)
            self.help_center.show()
    
    def remove_help_window(self):
        if self.help_center is not None:
            self.help_center.close()
            self.help_center.setParent(None)
            self.help_center.deleteLater()
            self.help_center = None