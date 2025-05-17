from PyQt5.QtWidgets import QPushButton
from PyQt5.QtCore import QPropertyAnimation, QSize, QEasingCurve
from PyQt5.QtGui import QFontMetrics
from res import get_icon, set_iconSize

class ExpandingButton(QPushButton):
    def __init__(self, object_name, icon_path, text, size = 25, parent=None):
        super().__init__(parent)
        self.full_text = text.upper()

        self.icon_path = icon_path

        self.setObjectName(object_name)
        self.setText("")
        self.setIcon(get_icon(self.icon_path))
        self.setIconSize(set_iconSize(size, size))
        if (size > 25):
            self.setStyleSheet(f"font-size: 17px;")

        self.icon_width = size + 5
        self.text_padding = 20  # Padding between icon and text and border

        self.normal_width = 40
        self.setFixedWidth(self.normal_width)

        self.anim = QPropertyAnimation(self, b"minimumWidth")
        self.anim.setDuration(200)
        self.anim.setEasingCurve(QEasingCurve.OutQuad)

    def enterEvent(self, event):
        self.setText(self.full_text)
        self.setIcon(get_icon(f"highlighted_{self.icon_path}"))
        
        expanded_width = self.calculate_expanded_width()
        self.anim.stop()
        self.anim.setStartValue(self.width())
        self.anim.setEndValue(expanded_width)
        self.anim.start()

        try:
            self.anim.finished.disconnect()
        except TypeError:
            pass

        super().enterEvent(event)

    def leaveEvent(self, event):
        self.setIcon(get_icon(self.icon_path))

        self.anim.stop()
        self.anim.setStartValue(self.width())
        self.anim.setEndValue(self.normal_width)
        self.anim.start()

        try:
            self.anim.finished.disconnect()
        except TypeError:
            pass

        self.anim.finished.connect(self._check_mouse_and_clear_text)

        super().leaveEvent(event)

    def _check_mouse_and_clear_text(self):
        if not self.underMouse() and self.width() <= self.normal_width:
            self.setText("")

    def calculate_expanded_width(self):
        font_metrics = QFontMetrics(self.font())
        text_width = font_metrics.width(self.full_text)
        return self.icon_width + text_width + self.text_padding