from PyQt5.QtWidgets import QMenu, QAction, QLabel, QWidgetAction, QActionGroup
from PyQt5.QtCore import pyqtSignal, QPropertyAnimation, QEasingCurve
from res import get_icon
from .wid_hover_button import HoverButton

class SortButton(HoverButton):
    sort_changed = pyqtSignal(str, str)

    def __init__(self, parent=None):
        super().__init__("sort", "sort.png", 30, parent)

        self.full_text = "SORT"
        self.setText("")

        self.current_sort_by = "Alphabetical"
        self.current_sort_order = "Ascending"

        self.icon_width = 35
        self.text_padding = 20
        self.normal_width = 40

        self.setFixedWidth(self.normal_width)

        self.anim = QPropertyAnimation(self, b"minimumWidth")
        self.anim.setDuration(200)
        self.anim.setEasingCurve(QEasingCurve.OutQuad)

        self.menu_open = False
        self.menu = QMenu(self)

        self.setMenu(None)  # prevent default popup
        self.clicked.connect(self.toggle_menu)

        self.setup_menu()

    def setup_menu(self):
        # Sort By header
        lbl_sort_by = QLabel("Sort By")
        lbl_sort_by.setStyleSheet("margin: 4px 10px; font-weight: bold;")
        act_sort_by = QWidgetAction(self)
        act_sort_by.setDefaultWidget(lbl_sort_by)
        self.menu.addAction(act_sort_by)

        self.sort_by_group = QActionGroup(self)
        self.sort_by_group.setExclusive(True)

        for option in ["Alphabetical", "Date Created", "Date Modified"]:
            action = QAction(option, self, checkable=True)
            self.menu.addAction(action)
            self.sort_by_group.addAction(action)
            action.triggered.connect(lambda checked, opt=option: self.sort_by_handler(checked, opt))

        self.menu.addSeparator()

        # Sort Order header
        lbl_sort_order = QLabel("Order")
        lbl_sort_order.setStyleSheet("margin: 4px 10px; font-weight: bold;")
        act_sort_order = QWidgetAction(self)
        act_sort_order.setDefaultWidget(lbl_sort_order)
        self.menu.addAction(act_sort_order)

        self.sort_order_group = QActionGroup(self)
        self.sort_order_group.setExclusive(True)

        for option in ["Ascending", "Descending"]:
            action = QAction(option, self, checkable=True)
            self.menu.addAction(action)
            self.sort_order_group.addAction(action)
            action.triggered.connect(lambda checked, opt=option: self.sort_order_handler(checked, opt))

        self.menu.aboutToShow.connect(self.on_menu_open)
        self.menu.aboutToHide.connect(self.on_menu_close)

    def sort_by_handler(self, checked, opt):
        if checked:
            self.current_sort_by = opt
            print(f"Sort By: {self.current_sort_by}")  # Debug print
            self.sort_changed.emit(self.current_sort_by, self.current_sort_order)

    def sort_order_handler(self, checked, opt):
        if checked:
            self.current_sort_order = opt
            print(f"Sort Order: {self.current_sort_order}")  # Debug print
            self.sort_changed.emit(self.current_sort_by, self.current_sort_order)

    def toggle_menu(self):
        if self.menu.isVisible():
            self.menu.hide()
        else:
            pos = self.mapToGlobal(self.rect().bottomLeft())
            self.menu.popup(pos)

    def on_menu_open(self):
        self.menu_open = True

    def on_menu_close(self):
        self.menu_open = False
        self.setIcon(get_icon(f"reg_{self.icon_path}"))

        # Start shrinking animation regardless of mouse state
        if self.width() > self.normal_width:
            self.anim.stop()
            self.anim.setStartValue(self.width())
            self.anim.setEndValue(self.normal_width)
            self.anim.start()
            # Clear text once animation finishes
            try:
                self.anim.finished.disconnect()
            except TypeError:
                pass
            self.anim.finished.connect(self._check_mouse_and_clear_text)


    def enterEvent(self, event):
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
        if not self.underMouse() and not self.menu_open and self.width() <= self.normal_width:
            self.setText("")

    def calculate_expanded_width(self):
        font_metrics = self.fontMetrics()
        return font_metrics.width(self.full_text) + self.icon_width + self.text_padding


