import sounddevice as sd
from res import get_icon, set_iconSize
from .wid_hover_button import HoverButton
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QScrollArea, QMenu, QWidgetAction, QActionGroup, QRadioButton, QSizePolicy, QAction, QPushButton
from PyQt5.QtCore import Qt, QPoint
from asr.caller import Voice_Mode, ASR

class SaveAsButton(HoverButton):
    def __init__(self, save_as_event, board_file, parent=None):
        super().__init__(None, 'mic_up.png', 40, parent=parent)
        self.parent = parent
        self.setIconSize(set_iconSize(20, 40))
        self.setMaximumWidth(20)
        self.setContentsMargins(0, 0, 0, 0)
        self.clicked.connect(self.show_save_optns)
        self.save_as_event = save_as_event
        self.board_file = board_file
    
    def show_save_optns(self):
        menu = QMenu(self)
        
        btn_save_as = QPushButton("Save As")
        btn_save_as.setStyleSheet("""
            QPushButton {
                border-radius: 0px;
                padding: 5px;
                font-size: 15px;
                font-weight: bold;
                text-align: center; 
                color: black;
            }

            QPushButton:hover {
                background-color: #00712d;
                color: white;
            }
        """)
        btn_save_as.clicked.connect(lambda _, f=self.save_as_event: f(self.board_file, True))
        
        save_as_action = QWidgetAction(self)
        save_as_action.setDefaultWidget(btn_save_as)
    
        menu.addAction(save_as_action)
        
        menu.adjustSize()
        btn_pos = self.parent.mapToGlobal(self.parent.rect().topRight())

        menu_height = menu.sizeHint().height()

        adjusted_pos = btn_pos - QPoint(0, menu_height)
        
        menu.exec_(adjusted_pos)