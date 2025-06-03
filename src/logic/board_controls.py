import copy
import json
import sys
import random
import math

from pathlib import Path

from PyQt5.QtWidgets import QWidget, QSizePolicy, QVBoxLayout, QFileDialog, QApplication, QMessageBox, QLabel
from PyQt5.QtCore import Qt, QTimer, QSizeF, QMarginsF, QStandardPaths
from PyQt5.QtGui import QPainter, QColor, QFont, QImage, QPdfWriter

from gui.windows.widgets.wid_confirm_ent import ConfirmDialog

from .equation_snapshot import EquationSnapshot
from .math_ent import MathEnt
from .equation import Equation
from .expression import Expression
from .math_ent_wrapper import MathEntWrapper
from .board_data import BoardData
from .graph_widget import GraphWidget
from .toast_widget import Toast

root_dir = Path(sys.executable).parent if hasattr(sys, 'frozen') else None

class BoardFile(QWidget):
    def __init__(self, scrollarea, parent=None, main_board = None, json_file = None):
        super().__init__(parent)
        
        self.parent = parent
        self.main_board = main_board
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
        
        self.buffer = QWidget(self)
        self.buffer.setFixedHeight(100)
        self.adjustSize()
        self.layout.addWidget(self.buffer, stretch = 0, alignment=Qt.AlignmentFlag.AlignTop)
        
        if json_file is not None:
            self.name = json_file
            board_data_dict = self.load_board(json_file)

            if board_data_dict is not None:
                self.board_data = BoardData.from_dict(board_data_dict) 
            else:
                QMessageBox.critical(self, "Error", f"Failed to load board data from {json_file}.")
                self.board_data = BoardData()
        else:
            self.name = None
            self.board_data = BoardData()
        
        self.undo_stack = [copy.deepcopy(self.board_data)]
        self.redo_stack = []  
        self.confirm_dialog = None     
        
        self.clear_board()
        self.gen_board()
        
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
            Toast(f"Invalid index {index}.", 2000, self.scrollarea)
            return

        self.board_data.current_math_ent_index = index
        math_ent = self.board_data.math_ent_list[index].math_ent
        history_index = math_ent.get_history_len() - 1

        self.board_data.math_ent_seq.append((index, history_index))
        self.board_data_changed()
        self.clear_board()
        self.gen_board()


    def add_math_ent(self, text):
        """ Adds a new EquationLabel and stores it in the undo stack. """
        wrapper = None
        if MathEnt.is_eq(text):
            wrapper = MathEntWrapper(Equation(text))
        elif MathEnt.is_expr(text):
            wrapper = MathEntWrapper(Expression(text))
            
        if wrapper is None:
            Toast('Invalid equation or expression.', 2000, self.scrollarea)
            return
            
        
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
        
        self.board_data.current_math_ent_index = index
        
        self.board_data_changed()
        
        self.gen_board(1)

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
        self.board_data.is_changed = True
        if modif:
            for i, j in self.board_data.math_ent_seq[:]:
                if i == index and j != 0:
                    self.board_data.math_ent_seq.remove((i, j))
        self.undo_stack.append(copy.deepcopy(self.board_data))
        self.redo_stack = []
    
    def save_board(self, save_as=False):
        """ Saves the current board content to a JSON file. """
        
        if root_dir is not None:
            save_folder = root_dir / "boards" / "saved_files"
        else:
            save_folder = Path("boards/saved_files")
            
        save_folder.mkdir(parents=True, exist_ok=True)
        
        file_path = save_folder / f"{self.name}.json" if self.name else None
        
        if save_as or self.name is None:
            save_name = self.name or 'untitled'
            
            options = QFileDialog.Options()
            new_file_path, _ = QFileDialog.getSaveFileName(
                self, "Save Board", str(save_folder / f"{save_name}.json"),
                "All Files ()", options=options
            )
        
            if not new_file_path:
                print("Save operation cancelled.")
                return
            
            file_path = Path(new_file_path)
        
        # Should not reach this point
        if not file_path:
            print("Save operation ERROR.")
            return
        
        if file_path.suffix.lower() != '.json':
            file_path = file_path.with_suffix('.json')
        
        self.board_data.is_changed = False
        self.board_data.update_date_modified()
        
        with file_path.open("w", encoding="utf-8") as file:
            json.dump(self.board_data.to_dict(), file, indent=4)
        
        self.name = file_path.stem
        self.main_board.update_lbl_title(self.name)
        
        Toast(f"Board saved as {self.name}.", 2000, self.scrollarea, (58, 182, 125))
        

    def load_board(self, board_file):
        """Loads board content from a JSON file directly without prompting."""
        
        if root_dir is not None:
            base_dir = root_dir / "boards" / "saved_files"
        else:
            base_dir = Path("boards/saved_files")
        base_dir.mkdir(parents=True, exist_ok=True)

        file_path = base_dir / f"{board_file}.json"

        if file_path.exists():
            try:
                with file_path.open("r", encoding="utf-8") as file:
                    data = json.load(file)  # Load the JSON content into a dictionary
                # Return the data so it can be passed to BoardData
                return data
            except (json.JSONDecodeError, IOError) as e:
                print(f"An error occurred while loading the board: {e}")
        else:
            print(f"The file {file_path} does not exist.")
            return None
    
    def clear_board(self):
        while self.layout.count():
            child = self.layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
                
    def gen_board(self, add_new = None):
        if hasattr(self, 'buffer') and self.buffer is not None:
            self.layout.removeWidget(self.buffer)
            self.buffer.deleteLater()
            self.buffer = None
        if len(self.board_data.math_ent_seq) == 0:
            print('Initial board gen')
            self.initial_label = QLabel("Board empty. Use your mic to input expressions or equations.", self)
            self.initial_label.setObjectName('initial_label')
            self.layout.addWidget(self.initial_label, stretch=0, alignment=Qt.AlignmentFlag.AlignTop)
            return
        elif hasattr(self, 'initial_label') and self.initial_label is not None:
            self.layout.removeWidget(self.initial_label)
            self.initial_label.deleteLater()
            self.initial_label = None
        
        seq = self.board_data.math_ent_seq if add_new is None else self.board_data.math_ent_seq[-add_new:]
        last_i = -1 if add_new is None else self.board_data.math_ent_seq[-add_new-1][0] if len(self.board_data.math_ent_seq) > add_new else -1
        
        for i, j in seq:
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
        
        self.buffer = QWidget(self)
        self.buffer.setFixedHeight(100)
        self.adjustSize()
        self.layout.addWidget(self.buffer, stretch = 0, alignment=Qt.AlignmentFlag.AlignTop)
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
            self.board_data.current_math_ent_index = index
        # Get math_ent
        if self.board_data.current_math_ent_index is None:
            Toast('No index provided.', 2000, self.scrollarea)
            return
        try:
            math_ent = self.board_data.math_ent_list[self.board_data.current_math_ent_index].math_ent
        except IndexError:
            Toast('Index is undefined.', 2000, self.scrollarea)
            return
        
        # IF CHAIN WILL RAISE:
        # MATH_ERRORS (math_errors.py)
        # ATTRIBUTEERROR (for equation specific methods applied to expressions)
        # INDEXERROR (for trying to access command arguments that weren't supplied)
        # MUST IMPLEMENT ERROR CATCHING.
        new_added_ents = 1
        try:
            if command[0] == 'add':
                if len(command) > 2:
                    math_ent.add(Expression(command[1]), command[2])
                else:    
                    math_ent.add(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'sub':
                if len(command) > 2:
                    math_ent.sub(Expression(command[1]), command[2])
                else:
                    math_ent.sub(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'mult':
                if len(command) > 2:
                    math_ent.mult(Expression(command[1]), command[2])
                else:
                    math_ent.mult(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'div':
                if len(command) > 2:
                    math_ent.div(Expression(command[1]), command[2])
                else:
                    math_ent.div(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'raise_to':
                if len(command) > 2:
                    math_ent.raise_to(Expression(command[1]), command[2])
                else:
                    math_ent.raise_to(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'square':
                math_ent.square()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'cube':
                math_ent.cube()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'squareroot':
                math_ent.squareroot()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'cuberoot':
                math_ent.cuberoot()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'factor_out':
                if len(command) > 1:
                    math_ent.factor_out(Expression(command[1]))
                else:
                    math_ent.factor_out_all()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'simplify':
                if len(command) > 1:
                    math_ent.simplify(command[1])
                else:
                    math_ent.simplify()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'differentiate':
                if len(command) > 1:
                    math_ent.setup_differentiation(Expression(command[1]))
                else:
                    math_ent.setup_differentiation()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'execute_differentiate':
                math_ent.differentiate_no_method()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'product_rule':
                new_added_ents = math_ent.product_rule()
                for i in range(-new_added_ents, 0):
                    self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()+i))
            elif command[0] == 'quotient_rule':
                new_added_ents = math_ent.quotient_rule()
                for i in range(-new_added_ents, 0):
                    self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()+i))
            elif command[0] == 'power_rule':
                new_added_ents = math_ent.power_rule()
                for i in range(-new_added_ents, 0):
                    self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()+i))
            elif command[0] == 'exponential_rule':
                new_added_ents = math_ent.exponential_rule()
                for i in range(-new_added_ents, 0):
                    self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()+i))
            elif command[0] == 'chain_rule':
                new_added_ents = math_ent.chain_rule()
                for i in range(-new_added_ents, 0):
                    self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()+i))
            elif command[0] == 'integrate':
                if len(command) > 1:
                    math_ent.setup_integration(Expression(command[1]))
                else:
                    math_ent.setup_integration()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'execute_integrate':
                math_ent.integrate_no_steps()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
                
            # SPECIAL CASE NEEDS ATTENTION BECAUSE OF FIXED STEPS
            elif command[0] == 'integrate_with_steps':
                self.board_data.integ_start_index = math_ent.get_history_len()
                math_ent.integrate_with_steps()
                self.board_data.integ_end_index = math_ent.get_history_len()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, self.board_data.integ_start_index))
                self.board_data.integ_start_index += 1
                self.board_data.in_integ_steps = self.board_data.integ_start_index < self.board_data.integ_end_index
            elif command[0] == 'next_integration_step': 
                if self.board_data.in_integ_steps:
                    self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, self.board_data.integ_start_index))
                    self.board_data.integ_start_index += 1
                    if self.board_data.integ_start_index >= self.board_data.integ_end_index:
                        self.board_data.in_integ_steps = False
                        self.board_data.integ_start_index = None
                        self.board_data.integ_end_index = None
            elif command[0] == 'all_integration_steps':
                if self.board_data.in_integ_steps:
                    new_added_ents = 0
                    while self.board_data.integ_start_index < self.board_data.integ_end_index:
                        self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, self.board_data.integ_start_index))
                        new_added_ents += 1
                        self.board_data.integ_start_index += 1
                    self.board_data.in_integ_steps = False
                    self.board_data.integ_start_index = None
                    self.board_data.integ_end_index = None
            elif command[0] == 'transpose_term':
                math_ent.transpose_term(Expression(command[1]))
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] == 'transpose_all':
                if isinstance(math_ent, Expression):
                    raise Exception('Statement not an equation.')
                if len(command) > 1:
                    if command[1] == 'to_left':
                        math_ent.transpose_all()
                    elif command[1] == 'to_right':
                        math_ent.transpose_all(False)
                else:
                    math_ent.transpose_all()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            elif command[0] ==  'distribute':
                math_ent.distribute()
                self.board_data.math_ent_seq.append((self.board_data.current_math_ent_index, math_ent.get_history_len()-1))
            else:
                print('Unrecognized command:', command[0])
                Toast(f'Unrecognized command: {command[0]}', 2000, self.scrollarea)
            self.board_data_changed()
            self.gen_board(new_added_ents)
        except Exception as e:
            print('EXCEPTION CAUGHT IN MODIFICATION:', str(e))
            Toast(str(e), 2000, parent=self.scrollarea)
                
    
    def add_graph(self, index = None):
        try:
            if index is not None:
                self.board_data.current_math_ent_index = index
            
            if self.board_data.current_math_ent_index is None:
                Toast('No index provided.', 2000, self.scrollarea)
                return
            
            math_ent = self.board_data.math_ent_list[self.board_data.current_math_ent_index].math_ent
            self.board_data.math_ent_seq.append((-1, (self.board_data.current_math_ent_index, math_ent.get_history_len()-1)))
            
            self.board_data_changed()
            self.gen_board(1)
        except:
            Toast('Graph cannot be done yet.', 2000, self.scrollarea)
            return
    
    def export_to_pdf(self):
        documents = Path(QStandardPaths.writableLocation(QStandardPaths.DocumentsLocation)).resolve()
        if not documents.exists():
            documents = Path.home()
        
        filename, _ = QFileDialog.getSaveFileName(
            self, "Save PDF", str(documents), "PDF Files (*.pdf)"
        )
        
        if not filename:
            return

        file_path = Path(filename)
        
        if file_path.suffix.lower() != '.pdf':
            file_path = file_path.with_suffix('.pdf')

        widget_size = self.size()
        
        pdf_writer = QPdfWriter(str(file_path))
        pdf_writer.setResolution(96)
        pdf_writer.setPageMargins(QMarginsF(0, 0, 0, 0))

        pdf_writer.setPageSizeMM(QSizeF(widget_size.width() * 25.4 / 96, widget_size.height() * 25.4 / 96))

        painter = QPainter(pdf_writer)
        self.render(painter)
        painter.end()
        
        Toast(f"Saved PDF as {file_path.name}.", 2000, self.scrollarea, (58, 182, 125))

    def receive_response(self, response):
        if self.confirm_dialog is not None:
            print(f"Received response: {response}")
            if response == "confirm":
                self.confirm_dialog.yes_clicked()
            elif response == "cancel":
                self.confirm_dialog.no_clicked()
        
    def maybe_add_ent(self, math_ent: str | None):
        if not MathEnt.is_eq(math_ent) and not MathEnt.is_expr(math_ent):
            Toast('Please enter a valid equation or expression.', 2000, self.scrollarea)
            return
        
        if MathEnt.is_eq(math_ent):
            math_ent = str(Equation(math_ent))
        elif MathEnt.is_expr(math_ent):
            math_ent = str(Expression(math_ent))
        
        self.confirm_dialog = ConfirmDialog(
            math_ent, board=self, timeout=8000, parent=self.scrollarea
        )
        self.confirm_dialog.show()
        
    def clear_confirm_dialog(self):
        self.confirm_dialog = None
        
    def is_changed(self):
        return self.board_data.is_changed
    
def mic_event(asr_instance):
    asr_instance.asr_caller(True)
    
def undo_event(board):
    board.undo()

def redo_event(board):
    board.redo()

def save_event(board, save_as=False):
    board.save_board(save_as)

def load_event(board, json_file):
    board.load_board(json_file)

def export_event(board):
    board.export_to_pdf()

def zoom_in_event(board):
    pass

def zoom_out_event(board):
    pass
