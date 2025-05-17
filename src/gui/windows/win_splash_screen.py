from PyQt5.QtWidgets import QWidget, QFrame, QLabel, QProgressBar, QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPainter
from gui.styles import load_stylesheet
from res import get_pixmap
from .win_main_window import UI_WindowManager

class UI_SplashScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.open_main_window()

        # self.setObjectName("win_splash_screen")
        # self.setWindowFlag(Qt.FramelessWindowHint)
        # self.setFixedSize(600, 400)

        # splash_stylesheet = load_stylesheet("splash_screen.qss")            # Loads the style sheets
        # self.setStyleSheet(splash_stylesheet) # Loads the styles

        # self.setup_ui()

        # print("Opening Talkboard...")

        # self.loading_progress()

    def paintEvent(self, event):
        painter = QPainter(self)
        # Draw the background scaled to the size of the widget
        painter.drawPixmap(self.rect(), get_pixmap("splash_bg.png"))

    def setup_ui(self):
        # Main layout for the splash screen
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(60, 250, 60, 0)  # Positioning inside main window

        self.frm_splash = QFrame()
        self.frm_splash.setObjectName("frm_splash")
        self.frm_splash.setFixedSize(480, 80)  # Optional: set fixed size for the splash box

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

        self.lbl_splash_percent = QLabel()
        self.lbl_splash_percent.setObjectName("lbl_splash_percent")

        self.bar_splash_progress = QProgressBar()
        self.bar_splash_progress.setFormat("")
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

    def loading_progress(self):
        self.progress = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_progress)
        self.timer.start(100)  # update every 50 milliseconds

    def update_progress(self):
        if self.progress >= 100:
            self.timer.stop()
            self.open_main_window()
            return

        self.bar_splash_progress.setValue(self.progress)
        self.lbl_splash_percent.setText(f"{self.progress} %")
        self.progress += 1

    def open_main_window(self):
        self.close()
        main_section = UI_WindowManager()
        main_section.show()
