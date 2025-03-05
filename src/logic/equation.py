from .math_ent import MathEnt
import sympy

class Equation(MathEnt):
    def __init__(self, equation: str = ""):
        super().__init__()
        equation = equation.split("=")
        self._eq = sympy.Eq(sympy.sympify(equation[0], evaluate = False), sympy.sympify(equation[1], evaluate = False))
        self._history = [str(self)]
        
    def latexify(self, index : int = -1) -> str:
        if index < 0:
            return sympy.latex(self._eq)
        else:
            return sympy.latex(Equation(self._history[index])._eq)
    
    def __str__(self):
        return str(self._eq.lhs) + " = " + str(self._eq.rhs)