import sympy

class MathEnt:
    def __init__(self):
        self._history = []
        
    def is_expr(expression: str) -> bool:
        if "=" in expression:
            return False
        try:
            sympy.sympify(expression, evaluate = False)
            return True
        except:
            return False
    
    def is_eq(equation: str) -> bool:
        if "=" not in equation:
            return False
        try:
            equation = equation.split("=")
            sympy.Eq(sympy.sympify(equation[0], evaluate = False), sympy.sympify(equation[1], evaluate = False))
            return True
        except:
            return False
    
    def get_history_len(self) -> int:
        return self._history.length

    def get_text_hist(self, index : int):
        return self._history[index]