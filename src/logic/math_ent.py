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
            temp.lhs, temp.rhs
            return True
        except Exception as e:
            print(e)
            return False
    
    def evaluate(math_ent):
        safe_globals = {
            'Symbol': sympy.Symbol,
            'Function': sympy.Function,

            'Add': sympy.Add,
            'Mul': sympy.Mul,
            'Pow': sympy.Pow,
            'Rational': sympy.Rational,
            'Integer': sympy.Integer,
            'Float': sympy.Float,
            'NegativeOne': sympy.S.NegativeOne,

            'Derivative': sympy.Derivative,
            'Integral': sympy.Integral,
            'Limit': sympy.Limit,

            'Equality': sympy.Equality,
            'Unequality': sympy.Unequality,

            'Piecewise': sympy.Piecewise,
            'And': sympy.And,
            'Or': sympy.Or,
            'Not': sympy.Not,

            'Tuple': sympy.Tuple,
            'Dict': sympy.Dict,
            
            'sin': sympy.sin,
            'cos': sympy.cos,
            'tan': sympy.tan,
            'cot': sympy.cot,
            'sec': sympy.sec,
            'csc': sympy.csc,

            'asin': sympy.asin,
            'acos': sympy.acos,
            'atan': sympy.atan,
            'acot': sympy.acot,
            'asec': sympy.asec,
            'acsc': sympy.acsc,

            'sinh': sympy.sinh,
            'cosh': sympy.cosh,
            'tanh': sympy.tanh,
            'coth': sympy.coth,
            'asinh': sympy.asinh,
            'acosh': sympy.acosh,
            'atanh': sympy.atanh,

            'exp': sympy.exp,
            'log': sympy.log,
            'sqrt': sympy.sqrt,

            'Abs': sympy.Abs,
            'sign': sympy.sign,
            'ceiling': sympy.ceiling,
            'floor': sympy.floor,
            'Max': sympy.Max,
            'Min': sympy.Min,
        }
        
        try:
            print('EVALUATED:', str(eval(math_ent, safe_globals)))
        except Exception as e:
            print('EVALUATION ERROR:', e)
            
        return eval(math_ent, safe_globals)
    
    def get_history_len(self) -> int:
        return len(self._history)

    def get_text_hist(self, index : int):
        return self._history[index]