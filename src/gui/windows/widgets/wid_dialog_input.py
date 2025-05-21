from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QHBoxLayout, QPushButton, QSizePolicy
from PyQt5.QtCore import Qt
from gui.styles import load_stylesheet
from res import get_icon

class CustomInputDialog(QDialog):
    """
    A customizable modal input dialog that prompts the user to enter text.

    Args:
        title (str): The dialog window title.
        label (str): The label text displayed above the input field.
        parent (QWidget): Optional parent widget.
    """
    def __init__(self, title, label, parent=None):
        """
        Initializes the dialog with a label, text input field, and confirm/cancel buttons.

        The dialog is fixed size, modal, with customized window flags and icon.
        Loads stylesheet for consistent UI appearance.

        Args:
            title (str): The window title for the dialog.
            label (str): The descriptive label shown above the input box.
            parent (QWidget): Optional parent widget.
        """

        super().__init__(parent)

        # Initializing the attributes
        self.setWindowTitle(title)
        self.setFixedSize(500, 150) 
        self.setModal(True)
        self.setWindowFlags(Qt.Dialog | Qt.CustomizeWindowHint | Qt.WindowTitleHint)
        self.setWindowIcon(get_icon("reg_edit.png"))
        
        # Loading the stylesheet for this class
        dialog_stylesheet = load_stylesheet("dialog_boxes.qss")  # Load custom stylesheet
        self.setStyleSheet(dialog_stylesheet)

        self.input_text = None

        # Main vertical layout for dialog content
        lyt_dialog = QVBoxLayout(self)
        lyt_dialog.addWidget(QLabel(label))  # Add label above input

        # Text input field
        self.etxt_new_name = QLineEdit(self)
        self.etxt_new_name.setFixedHeight(40)
        lyt_dialog.addWidget(self.etxt_new_name)

        # Horizontal layout for confirm and cancel buttons
        lyt_buttons = QHBoxLayout()
        lyt_buttons.setContentsMargins(10, 0, 10, 0)
        lyt_buttons.setAlignment(Qt.AlignRight)  # Align buttons right

        # Buttons
        btn_confirm = QPushButton("CONFIRM")
        btn_cancel = QPushButton("CANCEL")

        # Set fixed sizes for buttons
        btn_confirm.setFixedSize(100, 50)
        btn_cancel.setFixedSize(100, 50)

        # Ensure buttons do not expand in layout
        btn_confirm.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        btn_cancel.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)

        # Add buttons to layout
        lyt_buttons.addWidget(btn_confirm)
        lyt_buttons.addWidget(btn_cancel)
        lyt_dialog.addLayout(lyt_buttons)

        # Connect button signals to dialog slots
        btn_confirm.clicked.connect(self.accept)
        btn_cancel.clicked.connect(self.reject)

    def getText(self):
        """
        Shows the dialog and returns the entered text if confirmed.

        Returns:
            tuple: (str, bool) where
                - str is the text entered by the user (empty string if canceled)
                - bool indicates whether the dialog was accepted (True) or rejected (False)
        """

        if self.exec_() == QDialog.Accepted:
            return self.etxt_new_name.text(), True
        else:
            return "", False
