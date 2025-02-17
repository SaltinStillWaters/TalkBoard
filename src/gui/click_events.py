from PyQt5.QtCore import QObject, QEvent, Qt
from PyQt5.QtGui import QMouseEvent

class ClickEventFilter(QObject):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.clicked = None  # Placeholder for the click handler

    def eventFilter(self, obj, event):
        if event.type() == QEvent.MouseButtonPress:
            mouse_event = QMouseEvent(event)
            if self.clicked:
                self.clicked(mouse_event)
            return True  # Event handled
        return False  # Event not handled