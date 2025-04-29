import copy
import json
import os
from PyQt5.QtWidgets import QWidget, QSizePolicy, QVBoxLayout, QFileDialog
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter, QColor, QFont, QImage
from .equation_snapshot import EquationSnapshot
from asr.voice_input import get_voice_input
from .math_ent import MathEnt
from .equation import Equation
from .expression import Expression
from .math_ent_wrapper import MathEntWrapper
from .board_data import BoardData
import sympy
import random
import math
 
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
        self.layout.setAlignment(Qt.AlignTop)
        self.setLayout(self.layout)
        
        self.board_data = BoardData()
        self.current_math_ent_index = None
        
        self.undo_stack = [copy.deepcopy(self.board_data)]
        self.redo_stack = []  
        

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setPen(self.color)
        painter.setFont(self.font)
        painter.setBrush(self.background_color)
        #painter.drawRect(self.rect())
    
    def gen_color(self):
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    def get_color_diff(self, color1, color2):
        return math.sqrt(sum((a - b) ** 2 for a, b in zip(color1, color2)))
    
    def is_color_unique(self, new_color):
        for color in self.board_data.color_dict.values():
            if self.get_color_diff(new_color, color) < 25:
                return False
        return True

    def add_math_ent(self, text):
        """ Adds a new EquationLabel and stores it in the undo stack. """
        if MathEnt.is_eq(text):
            wrapper = MathEntWrapper(Equation(text))
        elif MathEnt.is_expr(text):
            wrapper = MathEntWrapper(Expression(text))
        
        new_color = None
        while True:
            new_color = self.gen_color()
            if self.is_color_unique(new_color):
                break
        
        index = self.board_data.get_math_ent_no()
        self.board_data.color_dict[index] = new_color
        
        equation_label = EquationSnapshot(wrapper, 0, self, new_color, index, True)
        
        # add the math_ent to the board_data
        self.board_data.math_ent_list.append(wrapper)
        self.board_data.math_ent_seq.append((index, 0))
        
        
        
        self.current_math_ent_index = wrapper
        
        self.board_data_changed()
        
        self.layout.addWidget(equation_label, stretch = 0, alignment=Qt.AlignmentFlag.AlignTop)

    def undo(self):
        """ Undo the last added EquationLabel. """
        if len(self.undo_stack) > 1:
            self.redo_stack.append(self.undo_stack.pop())
            self.board_data = copy.deepcopy(self.undo_stack[-1])
            self.clear_board()
            self.gen_board()

    def redo(self):
        """ Redo the last undone EquationLabel. """
        if self.redo_stack:
            self.board_data = copy.deepcopy(self.redo_stack[-1])
            self.undo_stack.append(self.redo_stack.pop())
            self.clear_board()
            self.gen_board()
    
    def board_data_changed(self, modif=False, index=None):
        if modif:
            for i, j in self.board_data.math_ent_seq[:]:
                if i == index and j != 0:
                    self.board_data.math_ent_seq.remove((i, j))
        self.undo_stack.append(copy.deepcopy(self.board_data))
        self.redo_stack = []
    
    def save_board(self, filename="board.json"):
        """ Saves the current board content to a JSON file. """
        save_folder = "saved_files"
        os.makedirs(save_folder, exist_ok=True)

        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Board", os.path.join(save_folder, "untitled.json"),
            "All Files ()", options=options
        )
        
        self.board_data.update_date_modified()

        if file_path:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(json.dumps(self.board_data.to_dict(), indent=4))

    def load_board(self):
        """ Loads board content from a JSON file. """
        save_folder = "saved_files"
        os.makedirs(save_folder, exist_ok=True)

        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Board", os.path.join(save_folder, "untitled.json"),
            "All Files ()", options=options
        )

        if file_path:
            with open(file_path, "r", encoding="utf-8") as file:
                self.board_data = BoardData.from_dict(json.load(file))
        
        self.clear_board()
        self.gen_board()
    
    def clear_board(self):
        while self.layout.count():
            child = self.layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
                
    def gen_board(self):
        for i, j in self.board_data.math_ent_seq:
            if j == 0:
                snapshot = EquationSnapshot(self.board_data.math_ent_list[i], j, self, self.board_data.color_dict[i], i, True)
            else:
                snapshot = EquationSnapshot(self.board_data.math_ent_list[i], j, self, self.board_data.color_dict[i], i)
            snapshot.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
            self.layout.addWidget(snapshot, stretch = 0, alignment=Qt.AlignmentFlag.AlignTop)
    
    def action_done(self):
        self.undo_stack.append(copy.deepcopy(self.board_data))
    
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
        
    def modify_math_ent(self, index = None):
        print(self.board_data.color_dict)
        if index is not None:
            self.current_math_ent_index = index
        
        math_ent = self.board_data.math_ent_list[self.current_math_ent_index].math_ent
        math_ent.setup_definite_integration((Expression('x').expr, 2, 10))
        self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
        
        math_ent.definite_integrate()
        self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
        
        self.board_data_changed()
        self.clear_board()
        self.gen_board()

# Control functions
vb = 0
def mic_event(board):
    # input = get_voice_input()
    # print('input: ', input)
    # try:
    #     board.add_math_ent(input)
    # except:
    #     print('cant do it')
    global vb
    if vb == 0:
        board.add_math_ent("y = 3*x + x**2 + 2")
        vb = 1
    elif vb == 1:
        board.modify_math_ent(0)
        vb = 2
    else:
        board.add_math_ent("y = x**3 + 3/2*x + 13")
        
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
