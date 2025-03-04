from .math_ent import MathEnt
import sympy

class Expression(MathEnt):
    def __init__(self, expression: str = ""):
        super().__init__()
        self._expr = sympy.sympify(expression, evaluate = False)
        
    def latexify(self) -> str:
        return sympy.latex(self._expr)
    
    def __str__(self) -> str:
        return str(self._expr)