from PyQt5.QtCore import Qt, QEvent
from PyQt5.QtWidgets import QSizePolicy, QVBoxLayout, QWidget, QLabel, QPushButton

from gui.styles import add_frameShadow

from .wid_hover_button import HoverButton

from res import get_icon, set_iconSize

class CreateButton(QWidget):
    def __init__(self, window_manager, section):
        super().__init__()

        self.window_manager = window_manager
        self.section = section

        # Configure size constraints and policies
        self.setMinimumSize(300, 300)
        self.setMaximumWidth(400)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        # Set object name and CSS properties for styling and shadow effect
        self.setProperty("widget_class", "wid_board_instance")
        self.setObjectName("create_board_button")
        self.setStyleSheet("""
            QWidget#create_board_button {
                border-radius: 10px;
                background-color: #3ab67d;
            }
        """)
        self.setGraphicsEffect(add_frameShadow(0, 5, 0, 0, 113, 45, 50))
        self.setCursor(Qt.PointingHandCursor)
        self.setAttribute(Qt.WA_StyledBackground, True)

        # Build the UI elements inside this widget
        self.button = QPushButton(self)
        self.button.setIcon(get_icon("reg_create.png"))
        self.button.setIconSize(set_iconSize(60, 60))
        self.button.setAttribute(Qt.WA_TransparentForMouseEvents, True)
        self.button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: transparent;
            }
        """)
        self.label = QLabel("Create Board", self)
        self.label.setWordWrap(True)
        self.label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                color: #13714c;
                font-size: 24px;
                font-weight: bold;
            }
        """)
        
        # Inner container to group button and label closely
        self.content_widget = QWidget()
        self.content_widget.setStyleSheet("border-radius: 10px; background-color: #f5f5f5;")
        content_layout = QVBoxLayout()
        content_layout.setSpacing(2)  # small spacing between button and label
        
        content_layout.setContentsMargins(75, 80, 75, 80)
        content_layout.addWidget(self.button, alignment=Qt.AlignCenter)
        content_layout.addWidget(self.label, alignment=Qt.AlignCenter)
        self.content_widget.setLayout(content_layout)

        # Outer layout to center the group vertically
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addStretch()
        layout.addWidget(self.content_widget, alignment=Qt.AlignCenter)
        layout.addStretch()
        
        self.setLayout(layout)
        
        self.setAttribute(Qt.WA_Hover, True)
        self.setMouseTracking(True)
        self.button.setMouseTracking(True)
        self.label.setMouseTracking(True)
        
        self.installEventFilter(self)
        
        self.style().unpolish(self)
        self.style().polish(self)
        
        
    def mouseDoubleClickEvent(self, event):
        if self.section == 'Dashboard':
            self.window_manager.open_board(None, False)
        
    def eventFilter(self, source, event):
        if source is self:
            if event.type() == QEvent.HoverEnter:
                self.set_all_hover(True)
            elif event.type() == QEvent.HoverLeave:
                self.set_all_hover(False)
        return super().eventFilter(source, event)
    
    def set_all_hover(self, hovered):
        if hovered:
            # self.button.setIcon(get_icon("highlighted_create.png"))
            # self.label.setStyleSheet("""
            #     QLabel {
            #         color: #f5f5f5;
            #         background-color: transparent;
            #         font-size: 24px;
            #         font-weight: bold;
            #     }
            # """)
            self.content_widget.setStyleSheet("border-radius: 10px; background-color: #9BC7AD;")
        else:
            # self.button.setIcon(get_icon("reg_create.png"))
            # self.label.setStyleSheet("""
            #     QLabel {
            #         color: #13714c;
            #         background-color: transparent;
            #         font-size: 24px;
            #         font-weight: bold;
            #     }
            # """)
            self.content_widget.setStyleSheet("border-radius: 10px; background-color: #f5f5f5;")
        self.button.style().unpolish(self.button)
        self.button.style().polish(self.button)
        self.label.style().unpolish(self.label)
        self.label.style().polish(self.label)
        self.content_widget.style().unpolish(self.content_widget)
        self.content_widget.style().polish(self.content_widget)
        pass