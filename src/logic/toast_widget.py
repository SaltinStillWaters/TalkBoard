from PyQt5.QtWidgets import QWidget, QLabel, QGraphicsOpacityEffect
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation

class Toast(QWidget):
    def __init__(self, message, duration=2000, parent : QWidget =None, color=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.ToolTip)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.parent = parent
        if color is not None:
            self.setStyleSheet(f"""
                QLabel {{
                    background-color: rgba({color[0]}, {color[1]}, {color[2]}, 255);
                    color: white;
                    padding: 10px;
                    border-radius: 36px;
                    font-size: 20px;
                }}
            """)
        else:
            self.setStyleSheet("""
                QLabel {
                    background-color: rgba(150, 5, 5, 255);
                    color: white;
                    padding: 10px;
                    border-radius: 36px;
                    font-size: 20px;
                }
            """)
        
        label = QLabel(message, self)
        label.adjustSize()
        
        self.resize(label.size())
        
        
            
        self.opacity_effect = QGraphicsOpacityEffect(self)
        self.setGraphicsEffect(self.opacity_effect)

        self.show()

        # Automatically close after duration
        QTimer.singleShot(duration, lambda: self.fade_out(1000))
        
    def showEvent(self, event):
        if self.parent:
            # Get the global center-bottom of the parent
            parent_rect = self.parent.rect()
            global_pos = self.parent.mapToGlobal(parent_rect.center())
            global_pos2 = self.parent.mapToGlobal(parent_rect.topLeft())
            x = global_pos.x() - self.width() // 2
            y = global_pos2.y() + 10
            self.move(x, y)
        
    def fade_out(self, duration):
        try:
            self.anim = QPropertyAnimation(self.opacity_effect, b"opacity", self)
            self.anim.setDuration(duration)
            self.anim.setStartValue(1)
            self.anim.setEndValue(0)
            self.anim.finished.connect(self.close)
            self.anim.start()
        except:
            print("Error in fade_out animation")