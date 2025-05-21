import copy
import json
import os
import random
import math

import linker.link as link


from PyQt5.QtWidgets import QWidget, QSizePolicy, QVBoxLayout, QFileDialog, QApplication
from PyQt5.QtCore import Qt, QTimer, QSizeF, QMarginsF, QStandardPaths
from PyQt5.QtGui import QPainter, QColor, QFont, QImage, QPdfWriter

from .equation_snapshot import EquationSnapshot
from .math_ent import MathEnt
from .equation import Equation
from .expression import Expression
from .math_ent_wrapper import MathEntWrapper
from .board_data import BoardData
from .graph_widget import GraphWidget
from .toast_widget import Toast
from linker.command_handler import CommandStateManager as CSM

class BoardFile(QWidget):
    def __init__(self, scrollarea, parent=None, json_file = None):
        super().__init__(parent)
        self.parent = parent
        self.scrollarea = scrollarea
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
        
        if json_file is not None:
            board_data_dict = self.load_board(json_file)

            if board_data_dict is not None:
                self.board_data = BoardData.from_dict(board_data_dict) 
                self.gen_board()
        else:
            self.board_data = BoardData()
        
        self.undo_stack = [copy.deepcopy(self.board_data)]
        self.redo_stack = []  
        
        self.integ_start_index = None
        self.integ_end_index = None
        self.in_integ_steps = False        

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

    def redisplay(self, index):
        print('redisplay', index, len(self.board_data.math_ent_list))
        """Redisplays the latest state of an existing equation/expression."""
        if index < 0 or index >= len(self.board_data.math_ent_list):
            print('toast')
            Toast(f"Invalid index {index}.", 2000, self.parent)
            return

        self.current_math_ent_index = index
        math_ent = self.board_data.math_ent_list[index].math_ent
        history_index = math_ent.get_history_len() - 1

        self.board_data.math_ent_seq.append((index, history_index))
        self.board_data_changed()
        self.clear_board()
        self.gen_board()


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
        
        # add the math_ent to the board_data
        self.board_data.math_ent_list.append(wrapper)
        self.board_data.math_ent_seq.append((index, 0))
        
        self.current_math_ent_index = index
        
        self.board_data_changed()
        
        self.clear_board()
        self.gen_board()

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
        save_folder = "boards/saved_files"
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

    def load_board(self, board_file):
        """Loads board content from a JSON file directly without prompting."""
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "boards", "saved_files"))
        os.makedirs(base_dir, exist_ok=True)

        file_path = os.path.join(base_dir, f"{board_file}.json")

        if os.path.exists(file_path):
            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    data = json.load(file)  # Load the JSON content into a dictionary

                # Return the data so it can be passed to BoardData
                return data
            except (json.JSONDecodeError, IOError) as e:
                print(f"An error occurred while loading the board: {e}")
        else:
            print(f"The file {file_path} does not exist.")
            return None  # Return None if file doesn't exist
    
    def clear_board(self):
        while self.layout.count():
            child = self.layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
                
    def gen_board(self):
        last_i = -1
        for i, j in self.board_data.math_ent_seq:
            if i == -1:
                math_ent = self.board_data.math_ent_list[j[0]].math_ent
                if isinstance(math_ent, Equation):
                    graph_ent = Equation(math_ent.get_text_hist(j[1]))
                elif isinstance(math_ent, Expression):
                    graph_ent = Expression(math_ent.get_text_hist(j[1]))
                graph = GraphWidget(graph_ent, self)
                graph.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
                self.layout.addWidget(graph, stretch = 0, alignment=Qt.AlignmentFlag.AlignTop)
            else:
                if j == 0:
                    snapshot = EquationSnapshot(self.board_data.math_ent_list[i], j, self, self.board_data.color_dict[i], i, True, True)
                else:
                    if last_i == -1 or last_i != i:
                        snapshot = EquationSnapshot(self.board_data.math_ent_list[i], j, self, self.board_data.color_dict[i], i, True)
                    elif last_i == i:
                        snapshot = EquationSnapshot(self.board_data.math_ent_list[i], j, self, self.board_data.color_dict[i], i)
                last_i = i
                snapshot.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
                self.layout.addWidget(snapshot, stretch = 0, alignment=Qt.AlignmentFlag.AlignTop)
        
        buffer = QWidget()
        buffer.setFixedHeight(100)
        self.layout.addWidget(buffer, stretch = 0, alignment=Qt.AlignmentFlag.AlignTop)
        self.adjustSize()
        QApplication.processEvents()
        self.scroll_to_bottom()

    def scroll_to_bottom(self):
        def do_scroll():
            self.scrollarea.verticalScrollBar().setValue(self.scrollarea.verticalScrollBar().maximum())
        QTimer.singleShot(0, do_scroll)
        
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
        
    # command should be a tuple of (command, other args, ...)
    def modify_math_ent(self, command, index = None):
        print('-> From sympy. command:', command)
        if index is not None:
            self.current_math_ent_index = index
        # Get math_ent
        try:
            math_ent = self.board_data.math_ent_list[self.current_math_ent_index].math_ent
        except IndexError:
            Toast('Index is undefined.', 2000, self.parent)
            return
        
        # IF CHAIN WILL RAISE:
        # MATH_ERRORS (math_errors.py)
        # ATTRIBUTEERROR (for equation specific methods applied to expressions)
        # INDEXERROR (for trying to access command arguments that weren't supplied)
        # MUST IMPLEMENT ERROR CATCHING.
        try:
            if command[0] == 'add':
                if len(command) > 2:
                    math_ent.add(Expression(command[1]), command[2])
                else:    
                    math_ent.add(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'sub':
                if len(command) > 2:
                    math_ent.sub(Expression(command[1]), command[2])
                else:
                    math_ent.sub(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'mult':
                if len(command) > 2:
                    math_ent.mult(Expression(command[1]), command[2])
                else:
                    math_ent.mult(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'div':
                if len(command) > 2:
                    math_ent.div(Expression(command[1]), command[2])
                else:
                    math_ent.div(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'raise_to':
                if len(command) > 2:
                    math_ent.raise_to(Expression(command[1]), command[2])
                else:
                    math_ent.raise_to(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'square':
                math_ent.square()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'cube':
                math_ent.cube()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'squareroot':
                math_ent.squareroot()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'cuberoot':
                math_ent.cuberoot()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'factor_out':
                if len(command) > 1:
                    math_ent.factor_out(Expression(command[1]))
                else:
                    math_ent.factor_out_all()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'simplify':
                math_ent.simplify()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'differentiate':
                if len(command) > 1:
                    math_ent.setup_differentiation(Expression(command[1]))
                else:
                    math_ent.setup_differentiation()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'execute_differentiate':
                math_ent.differentiate_no_method()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'product_rule':
                math_ent.product_rule()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-2))
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'quotient_rule':
                math_ent.quotient_rule()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-2))
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'power_rule':
                math_ent.power_rule()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-2))
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'chain_rule':
                math_ent.chain_rule()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-2))
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'integrate':
                if len(command) > 1:
                    print('INTEGRATING with exp')
                    math_ent.setup_integration(Expression(command[1]))
                else:
                    print('INTEGRATING without exp')
                    math_ent.setup_integration()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'execute_integrate':
                math_ent.integrate_no_steps()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
                
            # SPECIAL CASE NEEDS ATTENTION BECAUSE OF FIXED STEPS
            elif command[0] == 'integrate_with_steps':
                self.integ_start_index = math_ent.get_history_len()
                math_ent.integrate_with_steps()
                self.integ_end_index = math_ent.get_history_len()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, self.integ_start_index))
                self.integ_start_index += 1
                self.in_integ_steps = self.integ_start_index < self.integ_end_index
            elif command[0] == 'next_integration_step': 
                if self.in_integ_steps:
                    self.board_data.math_ent_seq.append((self.current_math_ent_index, self.integ_start_index))
                    self.integ_start_index += 1
                    if self.integ_start_index >= self.integ_end_index:
                        self.in_integ_steps = False
                        self.integ_start_index = None
                        self.integ_end_index = None
            elif command[0] == 'all_integration_steps':
                if self.in_integ_steps:
                    while self.integ_start_index < self.integ_end_index:
                        self.board_data.math_ent_seq.append((self.current_math_ent_index, self.integ_start_index))
                        self.integ_start_index += 1
                    self.in_integ_steps = False
                    self.integ_start_index = None
                    self.integ_end_index = None
            elif command[0] == 'transpose_term':
                math_ent.transpose_term(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'transpose_all':
                if len(command) > 1:
                    if command[1] == 'to_left':
                        math_ent.transpose_all()
                    elif command[1] == 'to_right':
                        math_ent.transpose_all(False)
                else:
                    math_ent.transpose_all()
                self.board_data.math_ent_seq.append((self.current_math_ent_index, math_ent.get_history_len()-1))
            else:
                print('Unrecognized command:', command[0])
        except Exception as e:
            print(str(e))
            Toast(str(e), 2000, self.parent)
                
        self.board_data_changed()
        self.clear_board()
        self.gen_board()
    
    def add_graph(self, index = None):
        if index is not None:
            self.current_math_ent_index = index
        
        math_ent = self.board_data.math_ent_list[self.current_math_ent_index].math_ent
        self.board_data.math_ent_seq.append((-1, (self.current_math_ent_index, math_ent.get_history_len()-1)))
        
        self.board_data_changed()
        self.clear_board()
        self.gen_board()
    
    def export_to_pdf(self):
        documents = QStandardPaths.writableLocation(QStandardPaths.DocumentsLocation)
        if not os.path.exists(documents):
            documents = ""
        
        filename, _ = QFileDialog.getSaveFileName(
            self, "Save PDF", documents, "PDF Files (*.pdf)"
        )
        if not filename:
            return

        if not filename.lower().endswith('.pdf'):
            filename += '.pdf'

        widget_size = self.size()
        
        pdf_writer = QPdfWriter(filename)
        pdf_writer.setResolution(96)
        pdf_writer.setPageMargins(QMarginsF(0, 0, 0, 0))

        pdf_writer.setPageSizeMM(QSizeF(widget_size.width() * 25.4 / 96, widget_size.height() * 25.4 / 96))

        painter = QPainter(pdf_writer)
        self.render(painter)
        painter.end()

# Control functions
op = 'raise it to the power of'
vb = 0
test_inputs = [
    # {
    #     'sentence': "lets define the integral of <equation> respect to <expression>",
    #     'entities': [
    #         {'text': 'y = 3*x+55', 'type': 'equation'},
    #         {'text': 'x', 'type': 'expression'}
    #     ]
    # },
    {
        'sentence': "lets define <equation>",
        'entities': [
            {'text': 'y=x+2', 'type': 'equation'}
        ]
    },
    {
        'sentence': "graph the equation",
        'entities': []
    },
    {
        'sentence': "undo",
        'entities': []
    },
    {
        'sentence': "redo",
        'entities': []
    },
    {
        'sentence': "lets define <equation>",
        'entities': [
            {'text': 'y=x+3', 'type': 'equation'}
        ]
    },
    {
        'sentence': "switch to <expression>",
        'entities': [
            {'text': '3', 'type': 'expression'}
        ]
    },
    # {
    #     'sentence': f"then lets draw the equation",
    #     'entities': []
    # },
    {
        'sentence': "now lets solve for the integral",
        'entities': []
    },
    {
        'sentence': f"proceed",
        'entities': []
    },
    {
        'sentence': f"then transpose everything to the left side",
        'entities': []
    },
    {
        'sentence': f"simplify",
        'entities': []
    },
    {
        'sentence': f"now lets {op} <expression> to both sides",
        'entities': [
            {'text': '10', 'type': 'expression'},
        ]
    },
    {
        'sentence': f"then {op} <expression> to the left side",
        'entities': [
            {'text': '10', 'type': 'expression'},
        ]
    },
    {
        'sentence': f"then {op} <expression>",
        'entities': [
            {'text': '10', 'type': 'expression'},
        ]
    },
    {
        'sentence': f"simplify",
        'entities': []
    },
    {
        'sentence': f"then get the {op} of the left hand side",
        'entities': []
    },
    {
        'sentence': f"now lets apply  the {op} to the right side",
        'entities': []
    },
    {
        'sentence': f"now apply {op} to both sides",
        'entities': []
    },
    {
        'sentence': f"now {op} both sides",
        'entities': []
    },
    {
        'sentence': "lets execute the derivative operation",
        'entities': [
            {'text': 'x+1', 'type': 'expression'},
        ]
    },
    {
        'sentence': "then subtract <expression>",
        'entities': [
            {'text': 'x**2', 'type': 'expression'}
        ]
    },
    {
        'sentence': "lastly square the expression",
        'entities': []
    },
    {
        'sentence': "then switch to equation <expression>",
        'entities': [
            {'text': '0', 'type': 'expression'}
        ]
    },
    {
        'sentence': "lastly square the expression",
        'entities': []
    },
]

def mic_event(board, asr_instance):
    print('\n', '>'*150, '\n')
    global vb
    link.linker(board, test_inputs[vb]['sentence'], test_inputs[vb]['entities'])
    vb += 1
    
    # input = asr_caller()
    # print('input: ', input)
    # try:
    #     board.add_math_ent(input)
    # except:
    #     print('cant do it')

    # global vb
    # if vb == 0:
    #     board.add_math_ent("y = x + 2")
    #     vb = 1
    # elif vb == 1:
    #     board.modify_math_ent(['transpose_term', '2'], 0)
    #     vb = 2
    # elif vb == 2:
    #     board.modify_math_ent(['transpose_all', 'to_left'], 0)
    #     vb = 3
    # elif vb == 3:
    #     board.modify_math_ent(['next_integration_step'], 0)
    #     vb = 4
    # elif vb == 4:
    #     board.modify_math_ent(['all_integration_steps'], 0)
    #     vb = 5
    # elif vb == 5:
    #     board.modify_math_ent(['integrate_with_steps'], 1)
    #     vb = 6
    # elif vb == 6:
    #     board.modify_math_ent(['integrate', 'x'], 1)
    #     vb = 7
    # elif vb == 7:
    #     board.modify_math_ent(['execute_integrate'], 0)
    #     vb = 8
    # elif vb == 8:
    #     board.modify_math_ent(['all_integration_steps'], 1)
    #     vb = 9
    
def undo_event(board):
    board.undo()

def redo_event(board):
    board.redo()

def save_event(board):
    board.save_board()

def load_event(board, json_file):
    board.load_board(json_file)

def export_event(board):
    board.export_to_pdf()

def zoom_in_event(board):
    pass

def zoom_out_event(board):
    pass
