from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import pyqtSignal, Qt

class ClickableWidget(QWidget):
    clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:  # Check for left mouse button click
            self.clicked.emit()  # Emit the clicked signal
        super().mousePressEvent(event)  # Call the base class method if needed
