import sounddevice as sd
from res import get_icon, set_iconSize
from .wid_hover_button import HoverButton
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QScrollArea, QMenu, QWidgetAction, QActionGroup, QRadioButton, QSizePolicy, QAction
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
        
        save_as_action = QAction("Save As", self)
        menu.addAction(save_as_action)
        
        save_as_action.triggered.connect(lambda _, f=self.save_as_event: f(self.board_file, True))
        
        menu.adjustSize()
        btn_pos = self.parent.mapToGlobal(self.parent.rect().topRight())

        menu_height = menu.sizeHint().height()

        adjusted_pos = btn_pos - QPoint(0, menu_height)
        
        menu.exec_(adjusted_pos)