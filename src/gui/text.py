from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QPushButton
from PyQt5.QtCore import QPropertyAnimation, QSize, QEasingCurve
from PyQt5.QtGui import QIcon, QFontMetrics
import sys

class HoverButton(QPushButton):
    def __init__(self, icon_path, text, parent=None):
        super().__init__(parent)
        self.full_text = text
        self.setText("")
        self.setIcon(QIcon(icon_path))
        self.setIconSize(QSize(30, 30))
        self.setStyleSheet(" padding: 10px;")

        self.icon_width = 30
        self.text_padding = 20  # Padding between icon and text and border

        self.normal_width = 40
        self.setFixedWidth(self.normal_width)

        self.anim = QPropertyAnimation(self, b"minimumWidth")
        self.anim.setDuration(200)
        self.anim.setEasingCurve(QEasingCurve.OutQuad)

    def enterEvent(self, event):
        self.setText(self.full_text)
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


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hover Expand Button")
        self.setFixedSize(300, 200)

        layout = QHBoxLayout()

        button = HoverButton("C:\\Users\\mjtcm\\Documents\\SudoCodes\\TalkBoard\\src\\gui\\windows\\widgets\\board.png", "Go to Dashboard")  # Replace with your icon path
        layout.addWidget(button)

        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
