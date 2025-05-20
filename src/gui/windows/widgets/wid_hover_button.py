from PyQt5.QtWidgets import QPushButton
from PyQt5.QtGui import QEnterEvent
from PyQt5.QtCore import Qt
from res import get_icon, set_iconSize

class HoverButton(QPushButton):
    def __init__(self, object_name, icon_path, size, text = "", parent=None):
        super().__init__(parent)

        self.icon_path = icon_path

        if object_name is not None:
            self.setObjectName(f"btn_{object_name}")
        self.setText(text)
        self.setIcon(get_icon(f"reg_{self.icon_path}"))
        self.setIconSize(set_iconSize(size, size))
        self.setMaximumWidth(size + 20)  # button won't get wider than 80 px

        
        self.setAttribute(Qt.WA_Hover, True)
        self.setAttribute(Qt.WA_StyledBackground, True)
        

    def enterEvent(self, event: QEnterEvent):
        self.setIcon(get_icon(f"highlighted_{self.icon_path}"))
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.setIcon(get_icon(f"reg_{self.icon_path}"))
        super().leaveEvent(event)
