from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QWidget, QFrame, QLabel, QVBoxLayout, QHBoxLayout, QSizePolicy, QScrollArea, QMessageBox
from gui.styles import load_stylesheet, add_frameShadow
from gui.windows.widgets.wid_mic_menu import MicOptionsButton
from gui.windows.widgets.wid_save_as_menu import SaveAsButton
from logic import BoardFile, mic_event, undo_event, redo_event, save_event, export_event
from .widgets import HoverButton
from asr.caller import ASR
class UI_BoardWindow(QWidget):
    # Accept window_manager and a parameter for window title
    # If window title is not supplied, then default will be untitle board.
    def __init__(self, window_manager, json_file, asr_instance, is_existing_file = False): 
        super().__init__()

        self.json_file = json_file
        self.is_existing_file = is_existing_file
        self.asr_instance = asr_instance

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

        self.toolbar.setFixedSize(500, 100)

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
        self.btn_home = HoverButton("btn_home", "back2.png", 35)
        self.btn_home.setObjectName('btn_home')
            # Allow to switch back and display the dashboard.
        self.btn_home.clicked.connect(self.close_board_and_go_home)

        # Board Title
        self.lbl_board_title = QLabel(self.frm_header)
        self.lbl_board_title.setObjectName("lbl_board_title")
        if self.json_file == "" or self.json_file is None:
            self.lbl_board_title.setText("New Board")
        else:
            self.lbl_board_title.setText(self.json_file)
        self.lbl_board_title.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred) # Expands dynamically 
        
        # Add each element into the lyt_hdr_content
        self.lyt_header.addWidget(self.btn_home)
        self.lyt_header.addWidget(self.lbl_board_title)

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
            # ("save.png", save_event),
            # ("export.png", export_event),
            #("z_in.png", zoom_in_event),
            #("z_out.png", zoom_out_event)
        ]

        self.show_mic_button()
        self.lyt_toolbar.addWidget(self.micbtn)
        
        for icon, function in buttons:
            btn = HoverButton(None, icon, 40)
            btn.clicked.connect(lambda _, f=function: f(self.board_file))
            self.lyt_toolbar.addWidget(btn)
        
        self.show_save_button()
        self.lyt_toolbar.addWidget(self.savebtn)
        
        btn = HoverButton(None, "export.png", 40)
        btn.clicked.connect(lambda _, f=export_event: f(self.board_file))
        self.lyt_toolbar.addWidget(btn)
        

        self.toolbar.setLayout(self.lyt_toolbar)

    def show_mic_button(self):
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
    
    def show_save_button(self):
        self.savebtn = QWidget(self.toolbar)
        main_save_btn = HoverButton(None, "save.png", 40)
        main_save_btn.clicked.connect(lambda _, f=save_event: f(self.board_file))

        save_as_up = SaveAsButton(save_event, self.board_file, self.savebtn)
        save_as_up.setObjectName('save_as_btn')

        layout = QHBoxLayout()

        layout.addWidget(main_save_btn)
        layout.addWidget(save_as_up)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.savebtn.setLayout(layout)
    
        
    def close_board_and_go_home(self):
        # Let the window manager handle cleanup
        if self.board_file.is_changed():
            msg = QMessageBox(self)
            msg.setStyleSheet("""
                QMessageBox {
                    padding: 10px;
                }
                QPushButton {
                    background-color: #00712d;
                    padding: 4px 8px;
                    text-align: center;
                }
            """)
            msg.setWindowTitle("Unsaved Changes")
            msg.setText("You have unsaved changes. Do you want to save it before going back?")
            msg.setIcon(QMessageBox.Warning)
            msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No | QMessageBox.Cancel)
            msg.setDefaultButton(QMessageBox.Yes)
            
            result = msg.exec_()
            if result == QMessageBox.Yes:
                self.board_file.save_board()
            elif result == QMessageBox.Cancel:
                return
        self.window_manager.close_board(self)
        self.board_file.deleteLater()
        self.window_manager.show_dashboard()
        
    def update_lbl_title(self, new_title):
        self.json_file = new_title
        self.lbl_board_title.setText(self.json_file)
        self.setWindowTitle(f"TalkBoard - {self.json_file}")