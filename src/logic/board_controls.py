import copy
import json
import os
from PyQt5.QtWidgets import QWidget, QSizePolicy, QVBoxLayout, QFileDialog
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter, QColor, QFont, QImage
from .equation_snapshot import EquationSnapshot
from voice.voice_input import get_voice_input
from .math_ent import MathEnt
from .equation import Equation
from .expression import Expression
from .math_ent_wrapper import MathEntWrapper
from .board_data import BoardData
 
class BoardFile(QWidget):
    def __init__(self, parent=None, json_file=None):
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
        
        if (json_file != None):
            self.load_board(json_file)
            self.board_data = BoardData.from_dict(self.load_board)
            self.gen_board()
        else:
            self.board_data = BoardData()

        self.undo_stack = [copy.deepcopy(self.board_data)]
        self.redo_stack = []  
        

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setPen(self.color)
        painter.setFont(self.font)
        painter.setBrush(self.background_color)
        #painter.drawRect(self.rect())

    def add_math_ent(self, text):
        """ Adds a new EquationLabel and stores it in the undo stack. """
        if MathEnt.is_eq(text):
            wrapper = MathEntWrapper(Equation(text))
        elif MathEnt.is_expr(text):
            wrapper = MathEntWrapper(Expression(text))
        
        equation_label = EquationSnapshot(wrapper, 0, self)
        
        # add the math_ent to the board_data
        self.board_data.math_ent_list.append(wrapper)
        self.board_data.math_ent_seq.append((self.board_data.get_math_ent_no()-1, 0))
        self.board_data_changed()
        
        self.layout.addWidget(equation_label, stretch = 1, alignment=Qt.AlignmentFlag.AlignTop)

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
    
    def board_data_changed(self):
        self.undo_stack.append(copy.deepcopy(self.board_data))
        self.redo_stack = []
    
    def save_board(self, filename="board.json"):
        """ Saves the current board content to a JSON file. """
        save_folder = "saved_files"
        os.makedirs(save_folder, exist_ok=True)

        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Board", os.path.join(save_folder, "untitled.json"),
            "JSON Files (.json)", options=options
        )
        
        self.board_data.update_date_modified()

        if file_path:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(json.dumps(self.board_data.to_dict(), indent=4))

    def load_board(self, file):
        """ Loads board content from a JSON file. """
        save_folder = "saved_files"
        os.makedirs(save_folder, exist_ok=True)

        # Construct the full file path
        full_file_path = os.path.join(save_folder, file)

        # Check if the file exists
        if os.path.exists(full_file_path):
            try:
                if full_file_path:
                    with open(full_file_path, "r", encoding="utf-8") as file:
                        self.board_data = BoardData.from_dict(json.load(file))
                
                # Clear the current board
                self.clear_board()
                
                # Generate the board with the loaded data
                self.gen_board()
            except (json.JSONDecodeError, IOError) as e:
                print(f"An error occurred while loading the board: {e}")
        else:
            print(f"The file {full_file_path} does not exist.")
    
    def clear_board(self):
        while self.layout.count():
            child = self.layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
                
    def gen_board(self):
        for i, j in self.board_data.math_ent_seq:
            snapshot = EquationSnapshot(self.board_data.math_ent_list[i], j, self)
            self.layout.addWidget(snapshot, stretch = 1, alignment=Qt.AlignmentFlag.AlignTop)
    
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

# Control functions
def mic_event(board):
    input = get_voice_input()
    print('input: ', input)
    try:
        board.add_math_ent(input)
    except:
        print('cant do it')
    # board.add_math_ent("2*x**3+3*x/2+4=2")
        
def undo_event(board):
    board.undo()

def redo_event(board):
    board.redo()

def save_event(board):
    board.save_board()

def load_event(board, json_file):
    board.load_board(json_file)

def export_event(board):
    pass

def zoom_in_event(board):
    pass

def zoom_out_event(board):
    pass
