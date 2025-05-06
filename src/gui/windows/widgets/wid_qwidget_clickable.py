from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import pyqtSignal

class ClickableWidget(QWidget):
    clicked = pyqtSignal()

    def mousePressEvent(self, event):
        self.clicked.emit()
        super().mousePressEvent(event)
