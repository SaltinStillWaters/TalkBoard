# SAMPLE ONLY...

from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QMenu

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Button Click to Show Dropdown Menu")
        self.setGeometry(100, 100, 300, 200)

        self.layout = QVBoxLayout()

        # Button that triggers the dropdown menu
        self.button = QPushButton("Settings")
        self.button.setMenu(self.create_menu())  # Attach menu to button
        self.layout.addWidget(self.button)

        self.setLayout(self.layout)

    def create_menu(self):
        """Creates the dropdown menu with actions."""
        menu = QMenu()

        action1 = menu.addAction("Profile")
        action2 = menu.addAction("Settings")
        action3 = menu.addAction("Logout")

        # Connect actions to functions
        action1.triggered.connect(lambda: print("Profile clicked"))
        action2.triggered.connect(lambda: print("Settings clicked"))
        action3.triggered.connect(lambda: print("Logout clicked"))

        return menu

app = QApplication([])
window = MyWindow()
window.show()
app.exec_()
