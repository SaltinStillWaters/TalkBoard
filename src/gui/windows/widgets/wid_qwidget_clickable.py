from PyQt5.QtWidgets import QWidget, QLabel, QFrame
from PyQt5.QtCore import pyqtSignal, Qt
from res import get_pixmap

class ClickableWidget(QWidget):
    clicked = pyqtSignal()
    doubleClicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.is_selected = False
        self.setAttribute(Qt.WA_Hover, True)
        self.setAttribute(Qt.WA_StyledBackground, True)

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.doubleClicked.emit()
        super().mouseDoubleClickEvent(event)

    def enterEvent(self, event):
        if not self.is_selected:
            self.set_style_state("hover")
        super().enterEvent(event)

    def leaveEvent(self, event):
        if not self.is_selected:
            self.set_style_state("default")
        super().leaveEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.board_selected.emit(self)
            self.is_selected = True
            self.set_style_state("hover")
        elif event.button() == Qt.RightButton and hasattr(self, 'menu'):
            self.menu.exec_(self.mapToGlobal(event.pos()))
        super().mousePressEvent(event)

    def deselect(self):
        self.is_selected = False
        self.set_style_state("default")

    def set_style_state(self, state):
    # `state` could be "default", "hover", or "selected"
        self.setProperty("board_state", state)
        self.findChild(QFrame, "frm_board_deets").setProperty("board_state", state)
        self.findChild(QLabel, "lbl_board_title").setProperty("board_state", state)
        self.findChild(QLabel, "lbl_date_created").setProperty("board_state", state)
        self.findChild(QLabel, "lbl_date_modified").setProperty("board_state", state)

        self.style().unpolish(self)
        self.style().polish(self)
