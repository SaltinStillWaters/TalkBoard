from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QPushButton, QHBoxLayout, QSizePolicy
from PyQt5.QtCore import Qt
from gui.styles import load_stylesheet
from res import get_icon

class CustomMessageDialog(QDialog):
    def __init__(self, title, message, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setFixedSize(500, 150) 
        self.setModal(True)
        self.setWindowFlags(Qt.Dialog | Qt.CustomizeWindowHint | Qt.WindowTitleHint)

        dialog_stylesheet = load_stylesheet("dialog_boxes.qss")            # Loads the style sheets
        self.setStyleSheet(dialog_stylesheet) # Loads the styles

        lyt_dialog = QVBoxLayout(self)

        lbl_message = QLabel(message)
        lbl_message.setWordWrap(True)
        lyt_dialog.addWidget(lbl_message)

        lyt_buttons = QHBoxLayout()
        lyt_buttons.setContentsMargins(10, 0, 10, 0)
        lyt_buttons.setAlignment(Qt.AlignRight)  # Align buttons to the left

        btn_yes = QPushButton("Yes")
        btn_no = QPushButton("No")

        # Set fixed size (or you can use setMinimumSize / setMaximumSize if needed)
        btn_yes.setFixedSize(100, 50)
        btn_no.setFixedSize(100, 50)

        # Ensure they don't expand
        btn_yes.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        btn_no.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)

        lyt_buttons.addWidget(btn_yes)
        lyt_buttons.addWidget(btn_no)

        lyt_dialog.addLayout(lyt_buttons)

        btn_yes.clicked.connect(lambda: self.done(QDialog.Accepted))
        btn_no.clicked.connect(lambda: self.done(QDialog.Rejected))

    @staticmethod
    def question(parent, title, message):
        dlg = CustomMessageDialog(title, message, parent)
        result = dlg.exec_()
        return result == QDialog.Accepted
