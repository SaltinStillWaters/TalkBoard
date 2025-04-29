from .math_ent import MathEnt
import sympy

class Expression(MathEnt):
    def __init__(self, expression: str = ""):
        super().__init__()
        self.expr = sympy.parse_expr(expression, evaluate = False)
        self._history = [str(self)]
        
    def latexify(self, index : int = -1) -> str:
        if index < 0:
            return sympy.latex(self.expr)
        else:
            return sympy.latex(Expression(self._history[index]).expr)
    
    def __str__(self) -> str:
        return str(self.expr)
    
    def to_dict(self):
        return {
            "type": "Expression",
            "current_eq": str(self),
            "history": self._history
        }