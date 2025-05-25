from PyQt5.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont, QFontDatabase

from res import load_fonts
from PyQt5.QtWidgets import QHBoxLayout


class ConfirmDialog(QWidget):
    def __init__(self, math_ent, board, timeout=8000, parent=None):
        super().__init__(parent)
        self.board = board
        
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)

        fonts = load_fonts()
        font_type = 'Times New Roman'

        if fonts:
            font_families = QFontDatabase.applicationFontFamilies(fonts[2])
            
            if font_families:
                font_type = font_families[0]

        
        font = QFont(font_type, 14)
        self.setFont(font)

        self.math_ent = math_ent
        self.timeout = timeout

        self.label = QLabel(f"Did you mean to declare {math_ent}?")
        self.label.setObjectName('confirm_label')
        self.label.setStyleSheet("#confirm_label { color: black; background-color: transparent; }")
        self.label.setFont(QFont(font_type, 20, QFont.Bold))

        self.yes_btn = QPushButton("Yes")
        self.no_btn = QPushButton("No")
        self.yes_btn.setFont(font)
        self.no_btn.setFont(font)

        button_width = 80
        button_height = 32
        self.yes_btn.setFixedSize(button_width, button_height)
        self.no_btn.setFixedSize(button_width, button_height)

        self.yes_btn.clicked.connect(self.yes_clicked)
        self.no_btn.clicked.connect(self.no_clicked)

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.addWidget(self.yes_btn)
        btn_layout.addWidget(self.no_btn)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addLayout(btn_layout)
        self.setLayout(layout)
        
        # Set border and background color using stylesheet
        self.setObjectName('confirm_dialog')
        self.setStyleSheet("""
            #confirm_dialog {
                background-color: #eaebed;
                border: 10px solid #555555;
                border-radius: 20px;
                padding: 10px;
            }
            
            QPushButton {
                border-radius: 5px;
                padding: 10px 5px 10px 10px;

                font-size: 15px;
                font-weight: bold;
                text-align: left; 
                color: black;
            }

            QPushButton:hover {
                background-color: #00712d;
                color: white;
            }
        """)

        self.button_pressed = False
        
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.timeout_reached)
        self.timer.start(timeout)
        
        self.adjustSize()
    
    def showEvent(self, event):
        if self.parent():
            parent_rect = self.parent().rect()
            global_pos = self.parent().mapToGlobal(parent_rect.center())
            x = global_pos.x() - self.width() // 2
            y = global_pos.y() - self.height() // 2
            self.move(x, y)
        super().showEvent(event)

    def yes_clicked(self):
        self.button_pressed = True
        self.timer.stop()
        self.board.add_math_ent(self.math_ent)
        print(f"User confirmed declaration of {self.math_ent}.")
        self.board.clear_confirm_dialog()
        self.close()

    def no_clicked(self):
        self.button_pressed = True
        self.timer.stop()
        print(f"User declined declaration of {self.math_ent}.")
        self.close()

    def timeout_reached(self):
        if self.button_pressed:
            return
        print(f"No user response after {self.timeout/1000:.1f} seconds. Closing dialog.")
        self.board.clear_confirm_dialog()
        self.close()