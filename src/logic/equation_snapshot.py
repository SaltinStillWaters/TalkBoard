from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QWidget, QLineEdit, QVBoxLayout, QSizePolicy
from PyQt5.QtSvg import QSvgWidget
import matplotlib.pyplot as plt
import io
import svgutils
import os
from .math_ent import MathEnt
from .equation import Equation
from .expression import Expression
from .math_ent_wrapper import MathEntWrapper

class EquationSnapshot(QWidget):
    def __init__(self, math_ent_wrapper : MathEntWrapper, index, parent):
        super().__init__(parent)
        self.parent = parent
        self.__math_ent_wrapper = math_ent_wrapper
        self.__index = index
        
        self.__svg_latex = QSvgWidget(self)
        self.__svg_latex.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        
        self.__txte_equation = QLineEdit(self)
        
        font = QFont("Times New Roman", 30)
        self.__txte_equation.setText(self.__math_ent_wrapper.math_ent.get_text_hist(self.__index))
        self.__txte_equation.setFont(font)
        self.__txte_equation.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.__txte_equation.setMaximumHeight(100)
        self.__txte_equation.hide()
        
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)

        layout = QVBoxLayout(self)
        layout.addWidget(self.__svg_latex, stretch=0)
        layout.addWidget(self.__txte_equation, stretch=1)
        self.setLayout(layout)
        
        self.__render_latex()
        
        self.__svg_latex.mousePressEvent = self.enter_edit_mode
        self.__txte_equation.focusOutEvent = self.exit_edit_mode
        
    def __render_latex(self):
        plt.rcParams.update({
            "mathtext.fontset": 'stix',
        })
        fig = plt.figure()
        plt.text(0.5, 0.5, f'${self.__math_ent_wrapper.math_ent.latexify(self.__index)}$', fontsize=300, ha='center', va='center')
        plt.axis('off')

        plt.savefig('latex-temp.svg', format='svg', dpi = 300, bbox_inches='tight', pad_inches = 1)
    
        svg = svgutils.transform.fromfile('latex-temp.svg')
        orig_svg = svgutils.compose.SVG('latex-temp.svg')
        orig_svg.scale(0.2)
        
        width = str(float(svg.width.replace('pt', '')) * 0.2) + 'pt'
        height = str(float(svg.height.replace('pt', '')) * 0.2) + 'pt'
        
        svg_fig = svgutils.compose.Figure(width, height, orig_svg)
        
        plt.close(fig)
        
        buffer = io.StringIO(svg_fig.tostr().decode('utf-8').replace("encoding='ASCII'", "encoding='utf-8'"))
        buffer.seek(0)
        
        os.remove('latex-temp.svg')
        
        self.__svg_latex.load(bytearray(buffer.read(), encoding='utf-8'))
        self.__svg_latex.adjustSize()
    
    def enter_edit_mode(self, event):
        self.__svg_latex.hide()
        self.__txte_equation.show()
        self.__txte_equation.setFocus()

    def exit_edit_mode(self, event):
        self.__txte_equation.hide()
        text = self.__txte_equation.text()
        
        if MathEnt.is_eq(text):
            temp = Equation(text)
        elif MathEnt.is_expr(text):
            temp = Expression(text)
        
        if(str(self.__math_ent_wrapper.math_ent) != str(temp)):
            self.__math_ent_wrapper.math_ent = temp
            self.parent.board_data_changed()
        
        self.__txte_equation.setText(str(self.__math_ent_wrapper.math_ent))
        self.__render_latex()
        self.__svg_latex.show()
        
        