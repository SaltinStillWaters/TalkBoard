import json
from PyQt5.QtWidgets import QWidget, QSizePolicy, QVBoxLayout
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter, QColor, QFont, QImage
from .equation_snapshot import EquationSnapshot
from voice.voice_input import get_voice_input
from .math_ent import MathEnt
from .equation import Equation
from .expression import Expression
 
class BoardFile(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.font = QFont("Arial", 14)
        self.color = QColor("black")
        self.background_color = QColor("white")

        # Layout to hold multiple EquationLabels
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(10, 10, 10, 10)
        self.layout.setSpacing(5)
        self.setLayout(self.layout)

        # Undo/Redo Stacks
        self.undo_stack = []  
        self.redo_stack = []  
        # math_ent_list contains MathEnt objs
        self.math_ent_list = []
        # math_ent_seq contains tuple of index from math_ent_list (i) and index in history (j) - [i, j]
        self.math_ent_seq = []

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setPen(self.color)
        painter.setFont(self.font)
        painter.setBrush(self.background_color)
        #painter.drawRect(self.rect())

    def add_math_ent(self, text):
        """ Adds a new EquationLabel and stores it in the undo stack. """
        if MathEnt.is_eq(text):
            equation_label = EquationSnapshot(Equation(text), 0, self)
        elif MathEnt.is_expr(text):
            equation_label = EquationSnapshot(Expression(text), 0, self)
            
        self.layout.addWidget(equation_label, stretch = 1, alignment=Qt.AlignmentFlag.AlignTop)

        self.undo_stack.append(equation_label)
        self.redo_stack.clear()

    def undo(self):
        """ Undo the last added EquationLabel. """
        if self.undo_stack:
            label = self.undo_stack.pop()  
            self.layout.removeWidget(label)
            label.hide()
            self.redo_stack.append(label)

    def redo(self):
        """ Redo the last undone EquationLabel. """
        if self.redo_stack:
            label = self.redo_stack.pop()  
            self.layout.addWidget(label)
            label.show()
            self.undo_stack.append(label)
    
    def save_board(self, filename="board.json"):
        """ Saves the current board content to a JSON file. """
        data = {
            "equations": [label.text() for label in self.undo_stack]
        }
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_board(self, filename="board.json"):
        """ Loads board content from a JSON file. """
        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            # Clear current board
            while self.undo_stack:
                label = self.undo_stack.pop()
                self.layout.removeWidget(label)
                label.deleteLater()

            # Clear redo stack
            self.redo_stack.clear()

            # Retrieve equations
            for text in data.get("equations", []):
                self.add_math_ent(text)

        except FileNotFoundError:
            print("No saved board found.")
        except json.JSONDecodeError:
            print("Error loading JSON file.")

    def get_content_as_qimage(self):
        image = QImage(self.size(), QImage.Format_ARGB32)
        image.fill(self.background_color)
        painter = QPainter(image)
        self.render(painter)
        painter.end()
        return image
    
    def resizeEvent(self, event):
        """ Update the paint board when resized """
        self.update()

# Control functions
def mic_event(board):
    # input = get_voice_input()
    # print('input: ', input)
    # try:
    #     board.add_math_ent(input)
    # except:
    #     print('cant do it')
    board.add_math_ent("2*x**3+3*x/2+4=2")
        
def undo_event(board):
    board.undo()

def redo_event(board):
    board.redo()

def save_event(board):
    board.save_board()

def load_event(board):
    board.load_board()

def export_event(board):
    pass

def zoom_in_event(board):
    pass

def zoom_out_event(board):
    pass
