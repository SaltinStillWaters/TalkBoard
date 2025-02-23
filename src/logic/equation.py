from math_ent import MathEnt
import sympy

class Equation(MathEnt):
    def __init__(self, equation: str = ""):
        super().__init__()
        equation = equation.split("=")
        self._eq = sympy.Eq(sympy.sympify(equation[0], evaluate = False), sympy.sympify(equation[1], evaluate = False))

expr = Equation("x**2 + 2*x**2 + 2 = 2*x")
latex = sympy.latex(expr._eq)
print(latex)
        