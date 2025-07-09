from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QTextBrowser
from PyQt5.QtCore import Qt
from pathlib import Path
import sys

root_dir = Path(sys._MEIPASS) if hasattr(sys, 'frozen') else None
BASE_PATH = Path(__file__).resolve().parent.parent / 'html' if root_dir is None else root_dir / "gui" / "html"

class HelpWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Help Center")
        self.setMinimumSize(600, 650)
        self.setWindowFlags(
            Qt.Window |
            Qt.WindowTitleHint |
            Qt.WindowMinimizeButtonHint |
            Qt.WindowCloseButtonHint
        )

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        title = QLabel("Help Center")
        title.setStyleSheet("""
            font-size: 20pt;
            font-weight: bold;
            padding: 10px;
            background-color: #13714c;
            color: white;
            border-radius: 5px;
        """)
        layout.addWidget(title)

        self.help_text = QTextBrowser()
        self.help_text.setCursor(Qt.PointingHandCursor)
        self.help_text.setStyleSheet("""
            font-size: 9pt;
            padding-left: 15px;
        """)
        self.help_text.setReadOnly(True)
        self.help_text.setOpenExternalLinks(False)
        self.help_text.anchorClicked.connect(self.link_clicked)
        
        self.help_dict = {}
        
        for file in BASE_PATH.iterdir():
            if file.suffix == '.html':
                self.help_dict[file.name] = file.read_text(encoding='utf-8')
                
        self.help_text.setHtml(self.help_dict.get('home.html', 'Cannot load help content.'))
        
        layout.addWidget(self.help_text)
    
    def closeEvent(self, a0):
        self.parent().remove_help_window()
        return super().closeEvent(a0)
    
    def link_clicked(self, url):
        self.help_text.setHtml(self.help_dict.get(url.toString(), 'Cannot load help content.'))