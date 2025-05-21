from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QPushButton, QHBoxLayout, QSizePolicy
from PyQt5.QtCore import Qt
from gui.styles import load_stylesheet
from res import get_icon, get_pixmap

class CustomMessageDialog(QDialog):
    """
    A customizable modal dialog for displaying messages with optional buttons.

    Provides static helper methods to replace standard QMessageBox dialogs:
    question, information, warning, critical.
    """
    
    def __init__(self, title, message, buttons=("OK",), parent=None):
        """
        Initialize the dialog window with icon, message, and buttons.

        Sets a fixed size, modal behavior, and custom window flags.
        Loads a stylesheet for dialog styling.

        Args:
            title (str): Title text for the dialog window.
            message (str): Message content to show.
            buttons (tuple): Labels of buttons to show in the dialog.
            parent (QWidget): Optional parent widget.
        """

        super().__init__(parent)

        # Initializing the defualt attributes.
        self.setWindowTitle(title)
        self.setFixedSize(500, 150)
        self.setModal(True)
        self.setWindowFlags(Qt.Dialog | Qt.CustomizeWindowHint | Qt.WindowTitleHint)
        self.setWindowIcon(get_icon("reg_warning.png"))

        # Loads the stylins of dialog box
        dialog_stylesheet = load_stylesheet("dialog_boxes.qss")
        self.setStyleSheet(dialog_stylesheet)

        lyt_dialog = QVBoxLayout(self)

        # Horizontal layout for the warning icon and warning message
        lyt_content = QHBoxLayout()
        lyt_content.setContentsMargins(10, 0, 0, 0)
        lyt_content.setSpacing(15)  # Space between icon and text

        # Warning icon
        img_warning = QLabel()
        img_warning.setObjectName("img_warning")
        img_warning.setPixmap(get_pixmap("reg_warning.png").scaledToHeight(40, Qt.SmoothTransformation))
        img_warning.setFixedSize(40, 40)  # Enforce consistent icon size
        img_warning.setAlignment(Qt.AlignTop)

        # Message label
        lbl_message = QLabel(message)
        lbl_message.setObjectName("lbl_message")
        lbl_message.setWordWrap(True)
        lbl_message.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        lbl_message.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)

        # Add icon and message to content layout
        lyt_content.addWidget(img_warning, 0)  # Fixed size widget
        lyt_content.addWidget(lbl_message, 1)  # Expanding widget

        # Adding elements into the layout
        lyt_dialog.addLayout(lyt_content)

        # Horizontal layout for buttons
        lyt_buttons = QHBoxLayout()
        lyt_buttons.setContentsMargins(10, 0, 10, 0)
        lyt_buttons.setAlignment(Qt.AlignRight)

        self._result = QDialog.Rejected
        for text in buttons:
            btn = QPushButton(text)
            btn.setFixedSize(100, 50)
            btn.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)

            # Connect accept for "Yes" or "OK", reject otherwise
            if text.lower() in ["yes", "ok"]:
                btn.clicked.connect(lambda _, b=text: self.accept())
            else:
                btn.clicked.connect(lambda _, b=text: self.reject())

            lyt_buttons.addWidget(btn)

        lyt_dialog.addLayout(lyt_buttons)

    @staticmethod
    def question(parent, title, message):
        """
        Show a question dialog with "Yes" and "No" buttons.

        Args:
            parent (QWidget): The parent widget.
            title (str): The dialog window title.
            message (str): The question message.

        Returns:
            bool: True if "Yes" was clicked (Accepted), False otherwise.
        """

        dlg = CustomMessageDialog(title, message, buttons=("Yes", "No"), parent=parent)
        return dlg.exec_() == QDialog.Accepted

    @staticmethod
    def information(parent, title, message):
        """
        Show an information dialog with an "OK" button.

        Args:
            parent (QWidget): The parent widget.
            title (str): The dialog window title.
            message (str): The information message.
        """

        dlg = CustomMessageDialog(title, message, buttons=("OK",), parent=parent)
        dlg.exec_()

    @staticmethod
    def warning(parent, title, message):
        """
        Show a warning dialog with an "OK" button.

        Args:
            parent (QWidget): The parent widget.
            title (str): The dialog window title.
            message (str): The warning message.
        """

        dlg = CustomMessageDialog(title, message, buttons=("OK",), parent=parent)
        dlg.exec_()

    @staticmethod
    def critical(parent, title, message):
        """
        Show a critical error dialog with an "OK" button.

        Args:
            parent (QWidget): The parent widget.
            title (str): The dialog window title.
            message (str): The critical error message.
        """

        dlg = CustomMessageDialog(title, message, buttons=("OK",), parent=parent)
        dlg.exec_()
