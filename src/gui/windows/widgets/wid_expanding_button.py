from PyQt5.QtCore import QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFontMetrics
from res import get_icon
from .wid_hover_button import HoverButton

class ExpandingButton(HoverButton):
    def __init__(self, object_name, icon_path, text, size=25, parent=None):
        """
        Initializes a HoverButton that expands in width and shows text when hovered.

        Parameters:
        - object_name: Used to set the QPushButton's object name (used in styling)
        - icon_path: The base filename of the button icon (without 'reg_' or 'highlighted_')
        - text: The label text shown when the button is hovered
        - size: The base icon size (width and height), default is 25
        - parent: Optional QWidget parent
        """

        super().__init__(object_name, icon_path, size, parent)

        self.full_text = text.upper()  # Convert text to uppercase for styling
        self.icon_path = icon_path  # Store icon path for switching

        self.setText("")  # Start with no visible text

        self.icon_width = size + 5  # Space for icon
        self.text_padding = 10  # Padding between icon and text

        self.normal_width = 50  # Initial (collapsed) width
        self.setFixedWidth(self.normal_width)

        # Setup animation for expanding/shrinking effect
        self.anim = QPropertyAnimation(self, b"minimumWidth")
        self.anim.setDuration(200)
        self.anim.setEasingCurve(QEasingCurve.OutQuad)

    def calculate_expanded_width(self):
        """
        Calculates the full width needed to display the icon and the full text with padding.

        Returns:
        - Total width in pixels required to show icon and text
        """

        font_metrics = QFontMetrics(self.font())
        text_width = font_metrics.width(self.full_text)
        return self.icon_width + text_width + self.text_padding + 8  # Extra buffer for spacing

    def enterEvent(self, event):
        """
        Triggered when the mouse enters the button.
        Expands the button and displays the full text.
        """

        self.setText(self.full_text)
        self.setIcon(get_icon(f"highlighted_{self.icon_path}"))

        expanded_width = self.calculate_expanded_width()  # Compute final expanded width
        self.anim.stop()
        self.anim.setStartValue(self.width())
        self.anim.setEndValue(expanded_width)
        self.anim.start()

        # Ensure animation doesn't stack multiple signal connections
        try:
            self.anim.finished.disconnect()
        except TypeError:
            pass

        super().enterEvent(event)

    def leaveEvent(self, event):
        """
        Triggered when the mouse leaves the button.
        Shrinks the button back to its normal size and hides text.
        """
        
        self.setIcon(get_icon(f"highlighted_{self.icon_path}"))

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
        """
        Called after shrinking animation.
        Clears the text only if the mouse is no longer over the button.
        """

        if not self.underMouse() and self.width() <= self.normal_width:
            self.setText("")
