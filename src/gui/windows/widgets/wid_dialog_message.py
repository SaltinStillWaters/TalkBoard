from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QPushButton, QHBoxLayout, QSizePolicy
from PyQt5.QtCore import Qt
from gui.styles import load_stylesheet
from res import get_icon, get_pixmap

class CustomMessageDialog(QDialog):
    def __init__(self, title, message, buttons=("OK",), parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setFixedSize(500, 150)
        self.setModal(True)
        self.setWindowFlags(Qt.Dialog | Qt.CustomizeWindowHint | Qt.WindowTitleHint)
        self.setWindowIcon(get_icon("reg_warning.png"))

        dialog_stylesheet = load_stylesheet("dialog_boxes.qss")
        self.setStyleSheet(dialog_stylesheet)

        lyt_dialog = QVBoxLayout(self)

        lyt_content = QHBoxLayout()
        lyt_content.setContentsMargins(10, 0, 0, 0)
        lyt_content.setSpacing(15)  # Space between icon and text

        # Icon
        img_warning = QLabel()
        img_warning.setObjectName("img_warning")
        img_warning.setPixmap(get_pixmap("reg_warning.png").scaledToHeight(40, Qt.SmoothTransformation))
        img_warning.setFixedSize(40, 40)  # Enforce consistent icon size
        img_warning.setAlignment(Qt.AlignTop)

        # Message
        lbl_message = QLabel(message)
        lbl_message.setObjectName("lbl_message")
        lbl_message.setWordWrap(True)
        lbl_message.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        lbl_message.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)

        # Add icon and message with spacing
        lyt_content.addWidget(img_warning, 0)  # Stretch factor 0 = fixed
        lyt_content.addWidget(lbl_message, 1)  # Stretch factor 1 = flexible

        lyt_dialog.addLayout(lyt_content)

        lyt_buttons = QHBoxLayout()
        lyt_buttons.setContentsMargins(10, 0, 10, 0)
        lyt_buttons.setAlignment(Qt.AlignRight)

        self._result = QDialog.Rejected
        for text in buttons:
            btn = QPushButton(text)
            btn.setFixedSize(100, 50)
            btn.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)

            if text.lower() in ["yes", "ok"]:
                btn.clicked.connect(lambda _, b=text: self.accept())
            else:
                btn.clicked.connect(lambda _, b=text: self.reject())

            lyt_buttons.addWidget(btn)

        lyt_dialog.addLayout(lyt_buttons)

    # Replaces QMessageBox.question
    @staticmethod
    def question(parent, title, message):
        dlg = CustomMessageDialog(title, message, buttons=("Yes", "No"), parent=parent)
        return dlg.exec_() == QDialog.Accepted

    # Replaces QMessageBox.information
    @staticmethod
    def information(parent, title, message):
        dlg = CustomMessageDialog(title, message, buttons=("OK",), parent=parent)
        dlg.exec_()

    # Replaces QMessageBox.warning
    @staticmethod
    def warning(parent, title, message):
        dlg = CustomMessageDialog(title, message, buttons=("OK",), parent=parent)
        dlg.exec_()

    # Replaces QMessageBox.critical
    @staticmethod
    def critical(parent, title, message):
        dlg = CustomMessageDialog(title, message, buttons=("OK",), parent=parent)
        dlg.exec_()