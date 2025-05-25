import sounddevice as sd
import sys
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QWidget, QFrame, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QSizePolicy, QScrollArea, QMenu, QAction, QWidgetAction, QActionGroup, QRadioButton
from res import get_icon, set_iconSize
from gui.styles import load_stylesheet, add_frameShadow
from gui.windows.widgets.wid_mic_menu import MicOptionsButton
from logic import BoardFile, mic_event, undo_event, redo_event, save_event, export_event, zoom_in_event, zoom_out_event, load_event
from .widgets import HoverButton
from PyQt5.QtCore import Qt, QPoint
from config import Voice_Mode
from asr.caller import ASR
class UI_BoardWindow(QWidget):
    # Accept window_manager and a parameter for window title
    # If window title is not supplied, then default will be untitle board.
    def __init__(self, window_manager, json_file, is_existing_file = False): 
        super().__init__()

        self.json_file = json_file
        self.is_existing_file = is_existing_file

        self.setWindowTitle(f"TalkBoard - {self.json_file}")
        self.window_manager = window_manager  # Store reference to Main Window Manager

        # Applying Styles
        gen_stylesheet = load_stylesheet("general.qss")             # Loads the style sheets
        spec_stylesheet = load_stylesheet("board.qss")          # Loads the style sheets
        self.setStyleSheet(gen_stylesheet + "\n" + spec_stylesheet) # Loads the styles

        # For setting up the layouts and elements of the window.
        self.setup_ui()

        # Load board if JSON file is "untitled.json"
        # if json_file != "":
        #     load_event(self.board_file, json_file)

    def setup_ui(self):
        self.central_widget = self
        self.central_widget.setObjectName("central_widget")

        # Main Layout
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # Draws and displays each section in the window.
        self.show_header()
        
        self.scroll_body = QScrollArea()
        self.show_body()
        self.scroll_body.setWidget(self.frm_body)

        self.main_layout.addWidget(self.frm_header)
        
        self.scroll_body.setWidgetResizable(True)
        self.main_layout.addWidget(self.scroll_body)
        
        self.show_toolbar()
        
        self.frm_header.raise_()
    
        self.central_widget.setLayout(self.main_layout)

        self.toolbar.setFixedSize(440, 100)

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
        # For the Header Section (Name of the window)
        self.frm_header = QFrame(self.central_widget)
        self.frm_header.setObjectName("frm_header")
        self.frm_header.setFixedHeight(100)
            # Adds a shadow for depth effect
        self.frm_header.setGraphicsEffect(add_frameShadow(15, 0, 0, 0, 0, 0, 100))

        # Layout for Header
        self.lyt_header = QHBoxLayout(self.frm_header)  # Use Vertical Layout to stack elements
        self.lyt_header.setContentsMargins(25, 20, 25, 20)  # Set margins (left, top, right, bottom)
        self.lyt_header.setSpacing(10) # Space between widgets

        # Back button - To Dashboard
        self.btn_home = HoverButton("btn_home", "back.png", 35)
            # Allow to switch back and display the dashboard.
        self.btn_home.clicked.connect(self.close_board_and_go_home)

        # Board Title
        self.lbl_board_title = QLabel(self.frm_header)
        self.lbl_board_title.setObjectName("lbl_board_title")
        self.lbl_board_title.setText(self.json_file)
        self.lbl_board_title.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred) # Expands dynamically 
        
        # Board Settings Button
        self.btn_board_settings = HoverButton("btn_board_settings", "more.png", 25)
        
        # Add each element into the lyt_hdr_content
        self.lyt_header.addWidget(self.btn_home)
        self.lyt_header.addWidget(self.lbl_board_title)
        self.lyt_header.addWidget(self.btn_board_settings)

        self.frm_header.setLayout(self.lyt_header)


    def show_body(self):
        # Body Section
        self.frm_body = QWidget(self)
        self.lyt_body = QVBoxLayout(self.frm_body)

        print('in Board...')

        # Board File Area
        if (self.is_existing_file == False):
            self.board_file = BoardFile(self.scroll_body, self.frm_body, self)
        else:
            self.board_file = BoardFile(self.scroll_body, self.frm_body, self, json_file=self.json_file)
            
        self.board_file.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        self.lyt_body.addWidget(self.board_file, 1)

        # Toolbar
        # self.show_toolbar()
        # self.lyt_body.addWidget(self.toolbar, alignment=QtCore.Qt.AlignCenter)

        # Sets the layout for the Equation Section
        self.frm_body.setLayout(self.lyt_body)

    def show_toolbar(self):
        self.toolbar = QWidget(self)
        self.toolbar.setObjectName("toolbar")
        self.toolbar.setContentsMargins(20, 0, 20, 0)
            # Adds a shadow for depth effect
        self.toolbar.setGraphicsEffect(add_frameShadow(5, 0, 0, 0, 0, 0, 100))
        
        # Tool Bar Layout
        self.lyt_toolbar = QHBoxLayout(self.toolbar)

        # Toolbar Buttons
        buttons = [
            ("undo.png", undo_event),
            ("redo.png", redo_event),
            ("save.png", save_event),
            ("export.png", export_event),
            #("z_in.png", zoom_in_event),
            #("z_out.png", zoom_out_event)
        ]

        self.show_mic_button()
        self.lyt_toolbar.addWidget(self.micbtn)
        
        for icon, function in buttons:
            btn = HoverButton(None, icon, 40)
            btn.clicked.connect(lambda _, f=function: f(self.board_file))
            self.lyt_toolbar.addWidget(btn)

        self.toolbar.setLayout(self.lyt_toolbar)

    def show_mic_button(self):
        self.asr_instance = ASR()
        self.micbtn = QWidget(self.toolbar)
        main_mic_btn = HoverButton('main_mic_btn', "mic.png", 40)
        main_mic_btn.clicked.connect(lambda _, f=mic_event: f(self.asr_instance))

        self.opt_mic_btn = MicOptionsButton(self.asr_instance, self.micbtn)
        self.opt_mic_btn.setObjectName('opt_mic_btn')


        layout = QHBoxLayout()

        layout.addWidget(main_mic_btn)
        layout.addWidget(self.opt_mic_btn)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.micbtn.setLayout(layout)
        
    def close_board_and_go_home(self):
        # Let the window manager handle cleanup
        self.window_manager.close_board(self)
        self.window_manager.show_dashboard()
        
    def update_lbl_title(self, new_title):
        self.json_file = new_title
        self.lbl_board_title.setText(self.json_file)
        self.setWindowTitle(f"TalkBoard - {self.json_file}")