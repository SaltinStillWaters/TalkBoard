from .math_ent import MathEnt
import sympy
from .expression import Expression

class Equation(MathEnt):
    def __init__(self, equation: str = ""):
        super().__init__()
        equation = equation.split("=")
        self.eq = sympy.Eq(
            sympy.parse_expr(equation[0], evaluate = False),
            sympy.parse_expr(equation[1], evaluate = False)
        )
        self._history = [str(self)]
    
    def add(self, math_ent : Expression):
        if isinstance(math_ent, Expression):
            self.eq = sympy.Eq(
                sympy.Add(self.eq.lhs, math_ent.expr, evaluate = False), 
                sympy.Add(self.eq.rhs, math_ent.expr, evaluate = False)
            )
            self._history.append(str(self))
            
    def mult(self, math_ent : Expression):
        if isinstance(math_ent, Expression):
            self.eq = sympy.Eq(
                sympy.Mul(self.eq.lhs, math_ent.expr, evaluate = False), 
                sympy.Mul(self.eq.rhs, math_ent.expr, evaluate = False)
            )
            self._history.append(str(self))
    
    def raise_to(self, math_ent : Expression):
        if isinstance(math_ent, Expression):
            self.eq = sympy.Eq(
                sympy.Pow(self.eq.lhs, math_ent.expr, evaluate = False), 
                sympy.Pow(self.eq.rhs, math_ent.expr, evaluate = False)
            )
            self._history.append(str(self))
    
    def square(self):
        self.eq = sympy.Eq(
            sympy.Pow(self.eq.lhs, 2), 
            sympy.Pow(self.eq.rhs, 2)
        )
        self._history.append(str(self))
    
    def cube(self):
        self.eq = sympy.Eq(
            sympy.Pow(self.eq.lhs, 3), 
            sympy.Pow(self.eq.rhs, 3)
        )
        self._history.append(str(self))
    
    def squareroot(self):
        self.eq = sympy.Eq(
            sympy.sqrt(self.eq.lhs), 
            sympy.sqrt(self.eq.rhs)
        )
        self._history.append(str(self))
    
    def cuberoot(self):
        self.eq = sympy.Eq(
            sympy.Pow(self.eq.lhs, sympy.Rational(1, 3)), 
            sympy.Pow(self.eq.rhs, sympy.Rational(1, 3))
        )
        self._history.append(str(self))
    
    def transpose_term(self, math_ent : Expression):
        if isinstance(math_ent, Expression):
            self.eq = sympy.Eq(
                sympy.Add(self.eq.lhs, -math_ent.expr, evaluate = True),
                sympy.Add(self.eq.rhs, -math_ent.expr, evaluate = True)
            )
            self._history.append(str(self))
    
    def transpose_all(self, to_left : bool = True):
        if to_left:
            self.eq = sympy.Eq(
                sympy.Add(self.eq.lhs, -self.eq.rhs, evaluate = True),
                0
            )
        else:
            self.eq = sympy.Eq(
                0,
                sympy.Add(self.eq.rhs, -self.eq.lhs, evaluate = True)
            )
        self._history.append(str(self))
        
    def setup_differentiation(self, math_ent : Expression):
        if isinstance(math_ent, Expression):
            self.eq = sympy.Eq(
                sympy.Derivative(self.eq.lhs, math_ent.expr),
                sympy.Derivative(self.eq.rhs, math_ent.expr)
            )
            self._history.append(str(self))
    
    def differentiate(self):
        self.eq = sympy.Eq(
            self.eq.lhs, 
            self.eq.rhs.doit()
        )
        self._history.append(str(self))
    
    def setup_integration(self, math_ent : Expression):
        if isinstance(math_ent, Expression):
            self.eq = sympy.Eq(
                sympy.Integral(self.eq.lhs, math_ent.expr), 
                sympy.Integral(self.eq.rhs, math_ent.expr)
            )
            self._history.append(str(self))
    
    def setup_definite_integration(self, tpl : tuple):
        if isinstance(tpl[0], sympy.Expr):
            x = sympy.Symbol('x')
            self.eq = sympy.Eq(
                sympy.Integral(self.eq.lhs, (x, 2, 10)), 
                sympy.Integral(self.eq.rhs, (x, 2, 10))
            )
            print(self)
            self._history.append(str(self))
            
    def integrate(self):
        C = sympy.Symbol('c')
        self.eq = sympy.Eq(
            self.eq.lhs, 
            sympy.Add(Expression('('+str(self.eq.rhs.doit())+')').expr, C, evaluate = False)
        )
        self._history.append(str(self))
    
    def definite_integrate(self):
        C = sympy.Symbol('c')
        self.eq = sympy.Eq(
            self.eq.lhs, 
            self.eq.rhs.doit()
        )
        self._history.append(str(self))
    
    def latexify(self, index : int = -1) -> str:
        if index < 0:
            return sympy.latex(self.eq)
        else:
            return sympy.latex(Equation(self._history[index]).eq)
    
    def __str__(self):
        return str(self.eq.lhs) + " = " + str(self.eq.rhs)
    
    def to_dict(self):
        return {
            "type": "Equation",
            "current_eq": str(self),
            "history": self._history
        }
    
    def from_dict(data):
        obj = Equation(data["current_eq"])
        obj._history = data["history"]
        return obj