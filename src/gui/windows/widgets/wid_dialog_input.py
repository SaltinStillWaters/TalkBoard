from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QHBoxLayout, QPushButton
from PyQt5.QtCore import Qt
from gui.styles import load_stylesheet
from res import get_icon

class CustomInputDialog(QDialog):
    def __init__(self, title, label, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setFixedSize(500, 300) 
        self.setWindowModality(Qt.WindowModal)
        self.setWindowIcon(get_icon("Talkboard_Icon.png"))
        

        dialog_stylesheet = load_stylesheet("dialog_boxes.qss")            # Loads the style sheets
        self.setStyleSheet(dialog_stylesheet) # Loads the styles

        self.input_text = None

        # Layouts
        lyt_dialog = QVBoxLayout(self)
        lyt_dialog.addWidget(QLabel(label))

        # Text input
        self.etxt_new_name = QLineEdit(self)
        self.etxt_new_name.setFixedHeight(30)
        lyt_dialog.addWidget(self.etxt_new_name)

        # Buttons
        lyt_buttons = QHBoxLayout()
        btn_confirm = QPushButton("CONFIRM")
        btn_cancel = QPushButton("CANCEL")

        lyt_buttons.addWidget(btn_confirm)
        lyt_buttons.addWidget(btn_cancel)
        lyt_dialog.addLayout(lyt_buttons)

        # Connect signals
        btn_confirm.clicked.connect(self.accept)
        btn_cancel.clicked.connect(self.reject)

    def getText(self):
        if self.exec_() == QDialog.Accepted:
            return self.etxt_new_name.text(), True
        else:
            return "", False