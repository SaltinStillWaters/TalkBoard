from PyQt5.QtWidgets import QMenu, QAction, QLabel, QWidgetAction, QActionGroup
from PyQt5.QtCore import pyqtSignal, QPropertyAnimation, QEasingCurve
from res import get_icon
from .wid_hover_button import HoverButton

class SortButton(HoverButton):
    sort_changed = pyqtSignal(str, str)  # Custom signal emitted when sort settings are changed

    def __init__(self, sort_mode = None, parent=None):
        """
        Initialize the SortButton widget, setting up animations, sorting menu, 
        and default values for sort type and order.
        """

        super().__init__("sort", "sort.png", 30, parent)

        self.full_text = "SORT"               # Text to show on hover
        self.setText("")                      # Default no text shown

        self.current_sort_by = "Alphabetical" # Default sort type
        self.current_sort_order = "Ascending" # Default sort order

        self.icon_width = 35                  # Width reserved for icon
        self.text_padding = 20                # Padding between icon and text
        self.normal_width = 40                # Default collapsed width

        self.setFixedWidth(self.normal_width) # Set default fixed width of button

        # Setup animation for button resizing
        self.anim = QPropertyAnimation(self, b"minimumWidth")
        self.anim.setDuration(200)
        self.anim.setEasingCurve(QEasingCurve.OutQuad)

        self.menu_open = False                # Flag for menu state
        self.menu = QMenu(self)               # Create menu instance

        self.setMenu(None)                    # Disable default popup behavior
        self.clicked.connect(self.toggle_menu)  # Connect click to custom toggle

        self.setup_menu(sort_mode)                     # Populate menu items

    def setup_menu(self, sort_mode : str = None):
        """
        Set up the drop-down menu for sorting options, including sort-by
        and sort-order headers and their respective actions.
        """
        
        init_sort_by = None
        init_sort_order = None
        if sort_mode is not None:
            sort_mode = sort_mode.split("_")
            init_sort_order = sort_mode[-1].capitalize().strip()
            init_sort_by = ''
            for word in sort_mode[:-1]:
                init_sort_by += word.capitalize() + ' '
            init_sort_by = init_sort_by.strip()

        # Header: Sort By
        lbl_sort_by = QLabel("Sort By")
        lbl_sort_by.setStyleSheet("margin: 4px 10px; font-weight: bold;")
        act_sort_by = QWidgetAction(self)
        act_sort_by.setDefaultWidget(lbl_sort_by)
        self.menu.addAction(act_sort_by)

        self.sort_by_group = QActionGroup(self)
        self.sort_by_group.setExclusive(True)  # Only one option selectable

        # Add sort-by options
        for option in ["Alphabetical", "Date Created", "Date Modified"]:
            action = QAction(option, self, checkable=True)
            if init_sort_by == option:
                action.setChecked(True)
            self.menu.addAction(action)
            self.sort_by_group.addAction(action)
            # Use lambda to bind the current option
            action.triggered.connect(lambda checked, opt=option: self.sort_by_handler(checked, opt))

        self.menu.addSeparator()  # Add separator between groups

        # Header: Sort Order
        lbl_sort_order = QLabel("Order")
        lbl_sort_order.setStyleSheet("margin: 4px 10px; font-weight: bold;")
        act_sort_order = QWidgetAction(self)
        act_sort_order.setDefaultWidget(lbl_sort_order)
        self.menu.addAction(act_sort_order)

        self.sort_order_group = QActionGroup(self)
        self.sort_order_group.setExclusive(True)

        # Add sort-order options
        for option in ["Ascending", "Descending"]:
            action = QAction(option, self, checkable=True)
            if init_sort_order == option:
                action.setChecked(True)
            self.menu.addAction(action)
            self.sort_order_group.addAction(action)
            action.triggered.connect(lambda checked, opt=option: self.sort_order_handler(checked, opt))

        # Connect menu visibility signals
        self.menu.aboutToShow.connect(self.on_menu_open)
        self.menu.aboutToHide.connect(self.on_menu_close)

    def calculate_expanded_width(self):
            """
            Calculate the expanded width based on text and icon size
            to accommodate the full label.
            """

            font_metrics = self.fontMetrics()
            return font_metrics.width(self.full_text) + self.icon_width + self.text_padding


    # --------------------------------------------------------------------------------------
    # Functions for sorting
    def sort_by_handler(self, checked, opt):
        """
        Handle changes to the selected sort-by option.
        Emits signal if the option is selected.
        """

        if checked:
            self.current_sort_by = opt
            print(f"Sort By: {self.current_sort_by}")  # Debug print
            self.sort_changed.emit(self.current_sort_by, self.current_sort_order)

    def sort_order_handler(self, checked, opt):
        """
        Handle changes to the selected sort order.
        Emits signal if the option is selected.
        """

        if checked:
            self.current_sort_order = opt
            print(f"Sort Order: {self.current_sort_order}")  # Debug print
            self.sort_changed.emit(self.current_sort_by, self.current_sort_order)


    # --------------------------------------------------------------------------------------
    # Functions for actions performed by the menu
    def toggle_menu(self):
        """
        Toggle the display of the sorting menu.
        Shows the menu below the button if currently hidden.
        """

        if self.menu.isVisible():
            self.menu.hide()
        else:
            pos = self.mapToGlobal(self.rect().bottomLeft())  # Position at bottom-left of button
            self.menu.popup(pos)

    def on_menu_open(self):
        """
        Set the internal flag when the menu is opened.
        """

        self.menu_open = True

    def on_menu_close(self):
        """
        Handle button appearance when the menu is closed,
        including shrinking animation and restoring the icon.
        """

        self.menu_open = False
        self.setIcon(get_icon(f"reg_{self.icon_path}"))  # Restore regular icon

        if self.width() > self.normal_width:
            self.anim.stop()
            self.anim.setStartValue(self.width())
            self.anim.setEndValue(self.normal_width)
            self.anim.start()

            # Avoid multiple connections to the finished signal
            try:
                self.anim.finished.disconnect()
            except TypeError:
                pass

            self.anim.finished.connect(self._check_mouse_and_clear_text)


    # --------------------------------------------------------------------------------------
    # Functions for interaction
    def enterEvent(self, event):
        """
        Handle hover enter: show text, highlight icon, and animate width expansion.
        """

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
        """
        Handle hover leave: restore icon and animate width shrinking,
        unless menu is still open.
        """

        if self.menu_open:
            return

        self.setIcon(get_icon(f"reg_{self.icon_path}"))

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
        Clear the button text only if the mouse is no longer hovering
        and the menu is not open.
        """

        if not self.underMouse() and not self.menu_open and self.width() <= self.normal_width:
            self.setText("")

    