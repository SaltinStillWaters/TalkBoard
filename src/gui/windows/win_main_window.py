from PyQt5.QtWidgets import QMainWindow, QStackedWidget
from PyQt5.QtCore import Qt
from gui.windows.win_board import UI_BoardWindow
from res import get_icon
from .win_sections import UI_SectionWindow
from asr.caller import ASR

class UI_WindowManager(QMainWindow):
    """
    Main window manager class that handles switching between
    different main sections (Dashboard, Trashbin) and manages
    open board windows using a QStackedWidget for smooth transitions.
    
    Attributes:
        stack_window_manager (QStackedWidget): Central widget managing multiple windows.
        dashboard_window (UI_SectionWindow): The main dashboard window showing saved boards.
        trash_window (UI_SectionWindow): The trashbin window showing deleted boards.
    """

    def __init__(self):
        """
        Initialize the main window, set up UI properties,
        create dashboard and trashbin sections, and initialize
        the stacked widget for window management.
        """
        
        super().__init__()
        
        # Set basic window properties: title, icon, geometry, minimum size
        self.setWindowTitle("TalkBoard")
        self.setWindowIcon(get_icon("Talkboard_Icon.png"))
        self.setGeometry(100, 100, 1150, 750)
        self.setMinimumSize(1100, 650)

        # Create a QStackedWidget as central widget to manage multiple pages/windows
        self.stack_window_manager = QStackedWidget()
        self.setCentralWidget(self.stack_window_manager)

        # Dictionary to keep track of open board windows by filename
        self.open_windows = {}

        # Initialize main UI sections: Dashboard and Trashbin windows
        self.dashboard_window = UI_SectionWindow('Dashboard', self)
        self.trash_window = UI_SectionWindow('Trashbin', self)

        # Add these section windows to the stacked widget
        self.stack_window_manager.addWidget(self.dashboard_window)
        self.stack_window_manager.addWidget(self.trash_window)

        # Show the dashboard section by default
        self.stack_window_manager.setCurrentWidget(self.dashboard_window)

        # Maximize the window on startup
        self.showMaximized()

    def show_dashboard(self):
        """
        Switch to the Dashboard window and refresh the displayed boards.
        """

        print("Switching to Dashboard")
        self.dashboard_window.refresh_boards()
        self.stack_window_manager.setCurrentWidget(self.dashboard_window)

    def show_trashbin(self):
        """
        Switch to the Trashbin window and refresh the displayed boards.
        """

        print("Switching to Trash Bin")
        self.trash_window.refresh_boards()
        self.stack_window_manager.setCurrentWidget(self.trash_window)

    def open_board(self, file_name, is_existing_file):
        """
        Open a board window given its filename.
        If the board window is already open, switch to it.
        Otherwise, create a new board window, add it to the stack, and switch to it.

        Args:
            file_name (str): The filename of the board to open.
            is_existing_file (bool): True if the board file already exists.
        """

        print(f'Opening {file_name} board...')

        if file_name in self.open_windows:
            # Board window is already open, just switch to it
            board_window = self.open_windows[file_name]
            self.stack_window_manager.setCurrentWidget(board_window)
        else:
            # Create a new board window and add it to the manager
            board_window = UI_BoardWindow(self, file_name, is_existing_file)
            self.stack_window_manager.addWidget(board_window)
            self.open_windows[file_name] = board_window
            self.stack_window_manager.setCurrentWidget(board_window)

        # MUST BE CALLED WHEN OPENING BOARD
        ASR.switch_board(board_window.board_file)
        
    def close_board(self, board_window):
        """
        Close a given board window, remove it from the stacked widget,
        delete it, and remove its entry from the open_windows dictionary.

        Args:
            board_window (UI_BoardWindow): The board window instance to close.
        """

        # Iterate over all open windows to find the matching one
        for filename, window in list(self.open_windows.items()):
            if window == board_window:
                # MUST BE CALLED WHEN EXITING BOARD
                ASR.switch_board(None)
                
                # Remove from stacked widget and delete the widget
                self.stack_window_manager.removeWidget(window)
                window.deleteLater()
                # Remove from open windows dictionary
                del self.open_windows[filename]
                print(f"Board \"{filename}\" has been closed.")
                break