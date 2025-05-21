from PyQt5.QtWidgets import QWidget, QLabel, QFrame
from PyQt5.QtCore import pyqtSignal, Qt

class ClickableWidget(QWidget):
    clicked = pyqtSignal()          # Signal emitted on single left click (not used directly here, but available)
    doubleClicked = pyqtSignal()    # Signal emitted on double left click

    def __init__(self, parent=None):
        """
        Initialize the ClickableWidget with hover and style background attributes.
        Also sets default selection state to False.
        """

        super().__init__(parent)
        self.is_selected = False

        # Enable hover events
        self.setAttribute(Qt.WA_Hover, True)

        # Allow the widget to have custom styles via style sheets
        self.setAttribute(Qt.WA_StyledBackground, True)

    def mouseDoubleClickEvent(self, event):
        """
        Emit doubleClicked signal when the widget is double-clicked with the left mouse button.
        """

        if event.button() == Qt.LeftButton:
            self.doubleClicked.emit()
        super().mouseDoubleClickEvent(event)

    def enterEvent(self, event):
        """
        Trigger hover style when the mouse enters the widget area,
        only if the widget is not currently selected.
        """

        if not self.is_selected:
            self.set_style_state("hover")
        super().enterEvent(event)

    def leaveEvent(self, event):
        """
        Revert to default style when the mouse leaves the widget area,
        only if the widget is not currently selected.
        """

        if not self.is_selected:
            self.set_style_state("default")
        super().leaveEvent(event)

    def mousePressEvent(self, event):
        """
        Handle mouse press actions:
        - Left click: emit selection signal and apply hover style
        - Right click: if context menu exists, show it
        """

        if event.button() == Qt.LeftButton:
            self.board_selected.emit(self)  # Assumes a connected signal externally
            self.is_selected = True
            self.set_style_state("hover")

        elif event.button() == Qt.RightButton and hasattr(self, 'menu'):
            # If a right-click menu is set, show it at cursor position
            self.menu.exec_(self.mapToGlobal(event.pos()))

        super().mousePressEvent(event)

    def deselect(self):
        """
        Deselect the widget and revert it to the default style.
        """

        self.is_selected = False
        self.set_style_state("default")

    def set_style_state(self, state):
        """
        Apply a style state to the main widget and its child elements.
        `state` can be "default", "hover", or "selected".
        """
        
        self.setProperty("board_state", state)

        # Update state property for named child widgets (assumes proper objectName is set in UI)
        self.findChild(QFrame, "frm_board_deets").setProperty("board_state", state)
        self.findChild(QLabel, "lbl_board_title").setProperty("board_state", state)
        self.findChild(QLabel, "lbl_date_created").setProperty("board_state", state)
        self.findChild(QLabel, "lbl_date_modified").setProperty("board_state", state)

        # Refresh styling so changes take effect immediately
        self.style().unpolish(self)
        self.style().polish(self)
