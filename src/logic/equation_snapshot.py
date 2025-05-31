from PyQt5.QtGui import QFont, QFontDatabase
from PyQt5.QtWidgets import QWidget, QLineEdit, QVBoxLayout, QSizePolicy, QHBoxLayout, QFrame, QLabel
from PyQt5.QtSvg import QSvgWidget
import matplotlib.pyplot as plt
import io
import svgutils
import os
from PyQt5.QtCore import Qt
from .math_ent import MathEnt
from .equation import Equation
from .expression import Expression
from .math_ent_wrapper import MathEntWrapper
from res import load_fonts
from .toast_widget import Toast

class EquationSnapshot(QWidget):
    def __init__(self, math_ent_wrapper : MathEntWrapper, index, parent, color, ent_list_index, show_label = False, is_init = False):
        super().__init__(parent)
        self.parent = parent
        self.__math_ent_wrapper = math_ent_wrapper
        self.__index = index
        self.__ent_list_index = ent_list_index
        
        self.__svg_latex = QSvgWidget(self)
        self.__svg_latex.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        
        self.__txte_equation = QLineEdit(self)
        
        fonts = load_fonts()
        font_type = 'Times New Roman'

        if fonts:
            font_families = QFontDatabase.applicationFontFamilies(fonts[2])
            
            if font_families:
                font_type = font_families[0]
        
        self.__txte_equation.setText(self.__math_ent_wrapper.math_ent.get_text_hist(self.__index))
        self.__txte_equation.setFont(QFont(font_type, 30))
        self.__txte_equation.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.__txte_equation.setMaximumHeight(100)
        self.__txte_equation.setStyleSheet("margin-left: 60px;")
        self.__txte_equation.hide()
        
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)

        hlayout = QHBoxLayout(self)
        hlayout.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        
        self.color_rect = QFrame()
        self.color_rect.setFixedWidth(15)
        self.color_rect.setStyleSheet(f"background-color: rgb({color[0]}, {color[1]}, {color[2]});")
        hlayout.addWidget(self.color_rect, stretch=0)
        
        layout = QVBoxLayout()
        
        if show_label:
            label = QLabel(self)
            label.setText(f"STATEMENT {ent_list_index + 1}:")
            font = QFont(font_type, 20)
            font.setBold(True)
            label.setFont(font)
            label.setStyleSheet("margin-left: 60px;")
            label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            label.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
            layout.addWidget(label, stretch=0)
        
        layout.addWidget(self.__svg_latex, stretch=0)
        layout.addWidget(self.__txte_equation, stretch=1)
        
        hlayout.addLayout(layout, stretch=1)
        
        self.setLayout(hlayout)
        
        self.__render_latex()
        self.__txte_equation.setFixedHeight(self.__svg_latex.height())
        
        if is_init:
            self.__svg_latex.mousePressEvent = self.enter_edit_mode
            self.__txte_equation.focusOutEvent = self.exit_edit_mode
    
    def __render_latex(self):
        # plt.rcParams['text.usetex'] = True
        plt.rcParams.update({
            "mathtext.fontset": 'stix',
        })
        
        latex_str = self.__math_ent_wrapper.math_ent.latexify(self.__index)
        
        fig = plt.figure()
        plt.text(0.5, 0.5, f'${latex_str}$', fontsize=120, ha='left', va='center')
        plt.axis('off')

        plt.savefig('latex-temp.svg', format='svg', dpi = 500, bbox_inches='tight', pad_inches = 0)
    
        svg = svgutils.transform.fromfile('latex-temp.svg')
        orig_svg = svgutils.compose.SVG('latex-temp.svg')
        scale = 0.4
        orig_svg.scale(scale)
        
        width = str(float(svg.width.replace('pt', '')) * scale) + 'pt'
        height = str(float(svg.height.replace('pt', '')) * scale) + 'pt'
        
        svg_fig = svgutils.compose.Figure(width, height, orig_svg)
        
        plt.close(fig)
        
        buffer = io.StringIO(svg_fig.tostr().decode('utf-8').replace("encoding='ASCII'", "encoding='utf-8'"))
        buffer.seek(0)
        
        os.remove('latex-temp.svg')
        
        self.__svg_latex.load(bytearray(buffer.read(), encoding='utf-8'))
        self.__svg_latex.adjustSize()
    
    def enter_edit_mode(self, event):
        height_svg = self.__svg_latex.height()
        self.__svg_latex.hide()
        self.__txte_equation.show()
        height = self.__txte_equation.height()
        if height_svg > height:
            self.color_rect.setMinimumHeight(height_svg)
        self.__txte_equation.setFocus()

    def exit_edit_mode(self, event):
        self.__txte_equation.hide()
        text = self.__txte_equation.text()
        
        
        try:
            if text.strip() == '':
                raise Exception()
            if MathEnt.is_eq(text):
                temp = Equation(text)
            elif MathEnt.is_expr(text):
                temp = Expression(text)
            if(str(self.__math_ent_wrapper.math_ent.get_text_hist(self.__index)) != str(temp)):
                self.__math_ent_wrapper.math_ent = temp
                self.__txte_equation.setText(str(self.__math_ent_wrapper.math_ent.get_text_hist(self.__index)))
                self.parent.board_data_changed(modif=True, index=self.__ent_list_index)
                self.parent.clear_board()
                self.parent.gen_board()
                
        except Exception as e:
            self.__txte_equation.setText(str(self.__math_ent_wrapper.math_ent.get_text_hist(self.__index)))
            Toast('Please enter a valid equation or expression.', 2000, self.parent)
        
        self.__render_latex()
        self.__svg_latex.show()
        
        