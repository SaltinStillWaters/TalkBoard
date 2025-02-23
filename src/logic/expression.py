from math_ent import MathEnt
import sympy

class Expression(MathEnt):
    def __init__(self, expression: str = ""):
        super().__init__()
        self._expr = sympy.sympify(expression, evaluate = False)


expr = Expression("x**2 + 2*x**2 + 2")
latex = sympy.latex(expr._expr)
print(latex)
        
