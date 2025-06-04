from PyQt5.QtWidgets import QMainWindow, QStackedWidget
from PyQt5.QtCore import Qt
from gui.windows.win_board import UI_BoardWindow
from res import get_icon
from .win_sections import UI_SectionWindow
from asr.caller import ASR, Voice_Mode

import json
import sounddevice as sd
import traceback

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
        
        self.asr_instance = ASR()
        
        # Set basic window properties: title, icon, geometry, minimum size
        self.setWindowTitle("TalkBoard")
        self.setWindowIcon(get_icon("Talkboard_Icon.png"))
        self.setGeometry(100, 100, 1150, 750)
        self.setMinimumSize(1100, 650)
        
        self.dashboard_sort_mode = None
        self.trashbin_sort_mode = None

        self.load_preferences()

        # Create a QStackedWidget as central widget to manage multiple pages/windows
        self.stack_window_manager = QStackedWidget()
        self.setCentralWidget(self.stack_window_manager)

        # Initialize main UI sections: Dashboard and Trashbin windows
        self.dashboard_window = UI_SectionWindow('Dashboard', self.dashboard_sort_mode, self)
        self.trash_window = UI_SectionWindow('Trashbin', self.trashbin_sort_mode, self)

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
        self.load_preferences(True)
        self.stack_window_manager.removeWidget(self.dashboard_window)
        self.dashboard_window.setParent(None)
        self.dashboard_window.deleteLater()
        self.dashboard_window = UI_SectionWindow('Dashboard', self.dashboard_sort_mode, self)
        self.stack_window_manager.addWidget(self.dashboard_window)
        self.dashboard_window.refresh_boards()
        self.stack_window_manager.setCurrentWidget(self.dashboard_window)

    def show_trashbin(self):
        """
        Switch to the Trashbin window and refresh the displayed boards.
        """

        print("Switching to Trash Bin")
        self.load_preferences(True)
        self.stack_window_manager.removeWidget(self.trash_window)
        self.trash_window.setParent(None)
        self.trash_window.deleteLater()
        self.trash_window = UI_SectionWindow('Trashbin', self.trashbin_sort_mode, self)
        self.stack_window_manager.addWidget(self.trash_window)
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
        if file_name == None or file_name == "":
            print("Opening a new board")
            print("existing file:", is_existing_file)
        else:
            print(f'Opening {file_name} board...')
            print("existing file:", is_existing_file)

        board_window = UI_BoardWindow(self, file_name, self.asr_instance, is_existing_file)
        self.stack_window_manager.addWidget(board_window)
        self.stack_window_manager.setCurrentWidget(board_window)

        # MUST BE CALLED WHEN OPENING BOARD
        ASR.switch_board(board_window.board_file)
        
    def close_board(self, board_window):
        """
        Close a given board window, remove it from the stacked widget.

        Args:
            board_window (UI_BoardWindow): The board window instance to close.
        """
        ASR.switch_board(None)
        self.stack_window_manager.removeWidget(board_window)
        board_window.deleteLater()

    def load_preferences(self, early_return=False):
        try:
            with open('preferences.json', 'r') as f:
                try:
                    preferences = json.load(f)
                    mic_option = preferences.get('default_mic', None)
                    mic_mode = preferences.get('mic_mode', Voice_Mode.CLICK_TO_SPEAK)
                    self.dashboard_sort_mode = preferences.get('dashboard_sort_mode', None)
                    self.trashbin_sort_mode = preferences.get('trashbin_sort_mode', None)
                    if early_return:
                        return
                    
                    current_speaker = sd.default.device[1] if sd.default.device else None            
                    sd.default.device = (mic_option, current_speaker)
                    
                    self.asr_instance.switch_mode(Voice_Mode(mic_mode))
                    return
                except:
                    print('Unable to load preferences.json')
        except FileNotFoundError:
            print('No preferences.json found, using default settings')