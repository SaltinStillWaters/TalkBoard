from PyQt5.QtWidgets import (
    QApplication, QPushButton, QMenu, QAction, QLabel, QWidgetAction, QActionGroup
)
from PyQt5.QtCore import pyqtSignal
from .wid_expanding_button import ExpandingButton

class SortButton(ExpandingButton):
    sortByChanged = pyqtSignal(str)
    
    sortOrderChanged = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__("btn_sort", "sort.png", "Sort Options", 25, parent)

        # Create the menu
        self.menu = QMenu(self)
        self.setMenu(self.menu)

        # Category 1: Sort By (with label)
        header1 = QLabel("Sort By")
        header1.setStyleSheet("margin: 4px 10px; font-weight: bold;")
        header_action1 = QWidgetAction(self)
        header_action1.setDefaultWidget(header1)
        self.menu.addAction(header_action1)

        # Group for Sort By
        self.sort_by_group = QActionGroup(self)
        self.sort_by_group.setExclusive(True)

        for option in ["Alphabetical", "Date Created", "Date Modified"]:
            action = QAction(option, self, checkable=True)
            self.menu.addAction(action)
            self.sort_by_group.addAction(action)
            action.triggered.connect(lambda checked, opt=option: self.sortByChanged.emit(opt))

        self.menu.addSeparator()

        # Category 2: Order (with label)
        header2 = QLabel("Order")
        header2.setStyleSheet("margin: 4px 10px; font-weight: bold;")
        header_action2 = QWidgetAction(self)
        header_action2.setDefaultWidget(header2)
        self.menu.addAction(header_action2)

        # Group for Sort Order
        self.sort_order_group = QActionGroup(self)
        self.sort_order_group.setExclusive(True)

        for option in ["Ascending", "Descending"]:
            action = QAction(option, self, checkable=True)
            self.menu.addAction(action)
            self.sort_order_group.addAction(action)
            action.triggered.connect(lambda checked, opt=option: self.sortOrderChanged.emit(opt))

        # Initial state
        self.sortByChanged.connect(self.on_sort_by_changed)
        self.sortOrderChanged.connect(self.on_sort_order_changed)

    def on_sort_by_changed(self, value):
        print(f"Sort By selected: {value}")

    def on_sort_order_changed(self, value):
        print(f"Sort Order selected: {value}")
