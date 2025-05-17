import sys 
from PyQt5.QtWidgets import QApplication, QWidget, QFrame, QLabel, QProgressBar, QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import Qt, QTimer, QRect

class UI_SplashScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.setObjectName("win_splash_screen")
        self.setFixedSize(600, 400)

        self.setup_ui()

    def setup_ui(self):
        # Main layout for the splash screen
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(60, 230, 60, 20)  # Positioning inside main window

        self.frm_splash = QFrame()
        self.frm_splash.setObjectName("frm_splash")
        self.frm_splash.setFixedSize(500, 80)  # Optional: set fixed size for the splash box

        lyt_splash = QVBoxLayout()
        lyt_splash.setContentsMargins(0, 0, 0, 0)
        lyt_splash.setObjectName("lyt_splash")

        frm_status = QFrame()
        frm_status.setObjectName("frm_status")

        lyt_status = QHBoxLayout()
        lyt_status.setContentsMargins(0, 0, 0, 0)
        lyt_status.setObjectName("lyt_status")

        self.lbl_splash_status = QLabel("LOADING...")
        self.lbl_splash_status.setObjectName("lbl_splash_status")
        self.lbl_splash_percent = QLabel("50.00%")
        self.lbl_splash_percent.setObjectName("lbl_splash_percent")

        self.bar_splash_progress = QProgressBar()
        self.bar_splash_progress.setProperty("value", 24)
        self.bar_splash_progress.setObjectName("bar_splash_progress")

        self.lbl_splash_items = QLabel("Some Items Here")
        self.lbl_splash_items.setObjectName("lbl_splash_items")

        lyt_status.addWidget(self.lbl_splash_status)
        lyt_status.addWidget(self.lbl_splash_percent)
        frm_status.setLayout(lyt_status)

        lyt_splash.addWidget(frm_status)
        lyt_splash.addWidget(self.bar_splash_progress)
        lyt_splash.addWidget(self.lbl_splash_items)
        self.frm_splash.setLayout(lyt_splash)

        # Add the splash frame to the main layout
        main_layout.addWidget(self.frm_splash)