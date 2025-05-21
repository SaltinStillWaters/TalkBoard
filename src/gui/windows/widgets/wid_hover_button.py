from PyQt5.QtWidgets import QPushButton
from PyQt5.QtGui import QEnterEvent
from PyQt5.QtCore import Qt
from res import get_icon, set_iconSize

class HoverButton(QPushButton):
    def __init__(self, object_name, icon_path, size, text = "", parent=None):
        """
        Initialize a custom QPushButton that changes icon on hover.
        
        Parameters:
        - object_name: Identifier used to set the object name (prefixed with 'btn_')
        - icon_path: Base name of the icon file (without prefix like 'reg_' or 'highlighted_')
        - size: Icon size (width and height)
        - text: Optional button text (default: empty)
        - parent: Optional parent QWidget
        """

        super().__init__(parent)

        self.icon_path = icon_path  # Store base path to dynamically switch icons

        if object_name is not None:
            self.setObjectName(f"btn_{object_name}")  # Set unique object name (used for styling)

        self.setText(text)  # Set optional text
        self.setIcon(get_icon(f"reg_{self.icon_path}"))  # Set the default icon (non-hover)
        self.setIconSize(set_iconSize(size, size))  # Set icon size based on provided dimensions
        self.setMaximumWidth(size + 20)  # Limit button width for visual consistency

        # Enable hover and custom styling via Qt Style Sheets
        self.setAttribute(Qt.WA_Hover, True)
        self.setAttribute(Qt.WA_StyledBackground, True)

    def enterEvent(self, event: QEnterEvent):
        """
        Triggered when the mouse enters the button area.
        Changes icon to a highlighted version.
        """

        self.setIcon(get_icon(f"highlighted_{self.icon_path}"))  # Set highlighted icon
        super().enterEvent(event)

    def leaveEvent(self, event):
        """
        Triggered when the mouse leaves the button area.
        Reverts icon back to the regular version.
        """
        
        self.setIcon(get_icon(f"reg_{self.icon_path}"))  # Reset to regular icon
        super().leaveEvent(event)
