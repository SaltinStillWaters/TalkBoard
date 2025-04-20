from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QScrollArea,
    QLabel, QSizePolicy
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPalette
import sys

# Assuming FlowLayout is available in the same directory or adjust the import path accordingly
from windows.widgets import FlowLayout  

class SimpleWidget(QWidget):
    def __init__(self, text):
        super().__init__()
        self.setFixedSize(300, 300)  # Set fixed size

        # Set background color
        palette = self.palette()
        palette.setColor(QPalette.Background, QColor('green'))
        self.setAutoFillBackground(True)
        self.setPalette(palette)

        # Adding a border
        self.setStyleSheet("border: 2px solid black; background-color: green")  # Add a black border

        # Label to display text
        label = QLabel(text, self)
        label.setAlignment(Qt.AlignCenter)

        # Layout
        layout = QVBoxLayout(self)
        layout.addWidget(label)
        self.setLayout(layout)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("FlowLayout Test")
        self.resize(800, 600)

        # Main layout
        self.main_layout = QVBoxLayout()

        # Use FlowLayout for responsiveness
        self.flow_layout = FlowLayout(margin=10, spacing=10)

        # Create and add SimpleWidgets
        for i in range(5):
            widget = SimpleWidget(f"Widget {i + 1}")
            widget.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)  # Fixed size policy for the widgets
            self.flow_layout.addWidget(widget)

        # Widget to hold the flow layout
        flow_widget = QWidget()
        flow_widget.setLayout(self.flow_layout)

        # Scroll area to hold the flow layout
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setWidget(flow_widget)

        # Add scroll area to the main layout
        self.main_layout.addWidget(scroll_area)

        # Set central widget
        central_widget = QWidget()
        central_widget.setLayout(self.main_layout)
        self.setCentralWidget(central_widget)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())