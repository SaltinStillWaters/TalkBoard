from .math_ent import MathEnt
from .equation import Equation
from .expression import Expression

class MathEntWrapper:
    def __init__(self, math_ent : MathEnt):
        self.math_ent = math_ent
        
    def to_dict(self):
        return {
            "math_ent": self.math_ent.to_dict()
            }
        
    def from_dict(data):
        if data["math_ent"]["type"] == "Equation":
            obj = MathEntWrapper(Equation.from_dict(data["math_ent"]))
        elif data["math_ent"]["type"] == "Expression":
            obj = MathEntWrapper(Expression.from_dict(data["math_ent"]))
        return obj
    
    def __str__(self):
        return str(self.math_ent)