from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QMenu, QAction, QLabel, QWidgetAction


class SortButton(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sorting Menu (Flat Layout)")
        self.resize(300, 200)

        layout = QVBoxLayout(self)
        btn = QPushButton("Sort Options")
        layout.addWidget(btn)

        # Main Menu
        menu = QMenu()

        # --- Category 1 Header ---
        header1 = QLabel("Sort By")
        header1.setStyleSheet("margin: 4px 10px; font-weight: bold;")
        action_header1 = QWidgetAction(menu)
        action_header1.setDefaultWidget(header1)
        menu.addAction(action_header1)

        # Category 1 options
        for option in ["Alphabetical", "Creation", "Modified"]:
            action = QAction(option, self)
            action.setCheckable(True)
            action.triggered.connect(lambda checked, opt=option: self.set_sort_by(opt))
            menu.addAction(action)

        menu.addSeparator()

        # --- Category 2 Header ---
        header2 = QLabel("Order")
        header2.setStyleSheet("margin: 4px 10px; font-weight: bold;")
        action_header2 = QWidgetAction(menu)
        action_header2.setDefaultWidget(header2)
        menu.addAction(action_header2)

        # Category 2 options
        for option in ["Ascending", "Descending"]:
            action = QAction(option, self)
            action.setCheckable(True)
            action.triggered.connect(lambda checked, opt=option: self.set_sort_order(opt))
            menu.addAction(action)

        # Assign menu to button
        btn.setMenu(menu)

        # State
        self.current_sort_by = None
        self.current_sort_order = None

    def set_sort_by(self, option):
        self.current_sort_by = option
        print(f"Sort By: {self.current_sort_by}")

    def set_sort_order(self, option):
        self.current_sort_order = option
        print(f"Sort Order: {self.current_sort_order}")

if __name__ == "__main__":
    app = QApplication([])
    window = SortingMenuDemo()
    window.show()
    app.exec_()
