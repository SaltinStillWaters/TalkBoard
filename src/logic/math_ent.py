class MathEnt:
    def __init__(self):
        self._history = []
        
    def is_expr(string: str) -> bool:
        return "=" not in string
    
    def is_eq(string: str) -> bool:
        return "=" in string