import sympy

class MathEnt:
    def __init__(self):
        self._history = []
        
    def is_expr(expression: str) -> bool:
        if "=" in expression:
            return False
        try:
            sympy.parse_expr(expression, evaluate = False, transformations="all")
            return True
        except:
            return False
    
    def is_eq(equation: str) -> bool:
        if "=" not in equation:
            return False
        try:
            temp = sympy.parse_expr(equation, evaluate = False, transformations="all")
            if isinstance(temp, sympy.S.BooleanFalse) or isinstance(temp, sympy.S.BooleanTrue):
                return False
            return True
        except:
            return False
    
    def get_history_len(self) -> int:
        return len(self._history)

    def get_text_hist(self, index : int):
        return self._history[index]