from PyQt5.QtWidgets import QWidget, QTextEdit, QVBoxLayout, QSizePolicy
from PyQt5.QtSvg import QSvgWidget
from sympy import sympify, latex
import matplotlib.pyplot as plt
import io
import xml.etree.ElementTree as ET

class EquationSnapshot(QWidget):
    def __init__(self, equation_text: str = '', parent = None):
        # __equation_text is the normal notation (x**2 + 2)
        super().__init__(parent)
        self.__eq_text = equation_text
        self.__eq_latex = latex(sympify(self.__eq_text))
        
        self.__svg_latex = QSvgWidget(self)
        self.__svg_latex.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        
        self.__txte_equation = QTextEdit(self)
        self.__txte_equation.setText(self.__eq_text)
        self.__txte_equation.hide()
        
        layout = QVBoxLayout(self)
        layout.addWidget(self.__svg_latex)
        layout.addWidget(self.__txte_equation)
        self.setLayout(layout)
        
        self.__render_latex()
        
    def __render_latex(self):
        fig = plt.figure()
        plt.text(0.5, 0.5, f'${self.__eq_latex}$', fontsize=200, ha='center', va='center')
        plt.axis('off')

        buffer = io.StringIO()
        plt.savefig(buffer, format='svg', dpi = 300, bbox_inches='tight', pad_inches = 0)
        buffer.seek(0)
        plt.close(fig)

        
        self.__svg_latex.load(bytearray(buffer.read(), encoding='utf-8'))