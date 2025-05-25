from PyQt5.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qt5agg import (
    FigureCanvasQTAgg as FigureCanvas,
    NavigationToolbar2QT as NavigationToolbar
)
from PyQt5.QtWidgets import QSizePolicy
from .expression import Expression
from .equation import Equation
from .graph_toolbar import GraphToolbar
from matplotlib.figure import Figure
import numpy as np
import sympy as sp

class GraphWidget(QWidget):
    def __init__(self, math_ent, parent=None):
        super().__init__(parent)

        # Set up layout and matplotlib canvas
        self.figure = Figure(figsize=(8, 8), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.canvas.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.toolbar = GraphToolbar(self.canvas, self)

        layout = QVBoxLayout(self)
        layout.addWidget(self.toolbar)
        layout.addWidget(self.canvas, stretch=1)
        
        
        if isinstance(math_ent, Expression):
            if len(math_ent.expr.free_symbols) != 1:
                print("Expression must have exactly one variable.")
                return
            self.set_expression(math_ent.expr, math_ent.expr.free_symbols.pop())
        elif isinstance(math_ent, Equation):
            if len(math_ent.eq.rhs.free_symbols) != 1:
                print("RHS of equation must have exactly one variable.")
                return
            self.set_expression(math_ent.eq.rhs, math_ent.eq.rhs.free_symbols.pop())
        
        self.setLayout(layout)
            
    def set_expression(self, expr, var=sp.symbols('x')):
        self.figure.clear()
        ax = self.figure.add_subplot(1,1,1)

        f = sp.lambdify(var, expr, modules=['numpy'])

        ax.set_title(f"Graph of {expr}")
        ax.set_aspect("equal", adjustable='box')
        x_vals = np.linspace(-100, 100, 1000)
        y_vals = f(x_vals)
        ax.set_xlim(-20, 20)
        ax.set_ylim(-20, 20)
        ax.grid(True, which='both', linewidth=0.5, alpha=0.7)
        
        # Show x-axis and y-axis
        ax.spines['left'].set_position('zero')
        ax.spines['bottom'].set_position('zero')
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.xaxis.set_ticks_position('bottom')
        ax.yaxis.set_ticks_position('left')
 
        ax.plot(x_vals, y_vals)
        self.canvas.draw()