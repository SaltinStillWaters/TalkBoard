from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QWidget, QTextEdit, QVBoxLayout, QSizePolicy
from PyQt5.QtSvg import QSvgWidget
from sympy import sympify, latex
import matplotlib.pyplot as plt
import io
import svgutils
import os

class EquationSnapshot(QWidget):
    def __init__(self, equation_text: str = '', parent = None):
        # __eq_text is the normal notation (x**2 + 2)
        # __eq_latex is the latex notation (\(x^2 + 2\))
        super().__init__(parent)
        self.__eq_text = equation_text
        self.__eq_latex = latex(sympify(self.__eq_text))
        
        self.__svg_latex = QSvgWidget(self)
        self.__svg_latex.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        
        self.__txte_equation = QTextEdit(self)
        
        font = QFont("Arial", 30)
        self.__txte_equation.setText(self.__eq_text)
        self.__txte_equation.setFont(font)
        self.__txte_equation.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        self.__txte_equation.setSizeAdjustPolicy(QTextEdit.AdjustToContents)
        self.__txte_equation.setMaximumHeight(100)
        self.__txte_equation.hide()
        
        layout = QVBoxLayout(self)
        layout.addWidget(self.__svg_latex)
        layout.addWidget(self.__txte_equation)
        self.setLayout(layout)
        
        self.__render_latex()
        
        self.__svg_latex.mousePressEvent = self.enter_edit_mode
        self.__txte_equation.focusOutEvent = self.exit_edit_mode
        
    def __render_latex(self):
        fig = plt.figure()
        plt.text(0.5, 0.5, f'${self.__eq_latex}$', fontsize=300, ha='center', va='center')
        plt.axis('off')

        plt.savefig('latex-temp.svg', format='svg', dpi = 300, bbox_inches='tight', pad_inches = 0.1)
    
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
    
    def enter_edit_mode(self, event):
        self.__svg_latex.hide()
        self.__txte_equation.show()
        self.__txte_equation.setFocus()

    def exit_edit_mode(self, event):
        self.__txte_equation.hide()
        self.__eq_text = self.__txte_equation.toPlainText()
        self.__eq_latex = latex(sympify(self.__eq_text))
        self.__svg_latex.show()
        self.__render_latex()
        