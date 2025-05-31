from .math_ent import MathEnt
from .derivatives import Derivative
from .integrals import Integral
from .math_errors import MultipleDerivationError, MultipleIntegrationError, DerivativeSetupError, IntegralSetupError
import sympy

class Expression(MathEnt):
    def __init__(self, expression: str = ""):
        super().__init__()
        try:
            self.expr = MathEnt.evaluate(expression)
        except:
            self.expr = sympy.parse_expr(expression, evaluate = False, transformations='all')
        self._history = [str(self)]
        
        self.in_derivation = False
        self.in_integration = False
        if isinstance(self.expr, sympy.Derivative):
            self.in_derivation = True
        elif isinstance(self.expr, sympy.Integral):
            self.in_integration = True
    
    def add(self, math_ent, *args):
        if isinstance(math_ent, Expression):
            self.expr = sympy.parse_expr(f'({self.expr}) + ({math_ent.expr})', evaluate=False)
            self._history.append(str(self))
    
    def sub(self, math_ent, *args):
        if isinstance(math_ent, Expression):
            self.expr = sympy.Add(self.expr, -math_ent.expr, evaluate=False)
            print(str(self))
            self._history.append(str(self))
            
    def mult(self, math_ent, *args):
        if isinstance(math_ent, Expression):
            self.expr = sympy.parse_expr(f'({math_ent.expr}) * ({self.expr})', evaluate=False)
            self._history.append(str(self))
    
    def div(self, math_ent, *args):
        if isinstance(math_ent, Expression):
            self.expr = sympy.parse_expr(f'({self.expr}) / ({math_ent.expr})', evaluate=False)
            self._history.append(str(self))
    
    def raise_to(self, math_ent, *args):
        if isinstance(math_ent, Expression):
            self.expr = sympy.Pow(self.expr, math_ent.expr, evaluate = False)
            self._history.append(str(self))
    
    def square(self):
        self.expr = sympy.Pow(self.expr, 2, evaluate = False)
        self._history.append(str(self))
    
    def cube(self):
        self.expr = sympy.Pow(self.expr, 3, evaluate = False)
        self._history.append(str(self))
    
    def squareroot(self):
        self.expr = sympy.sqrt(self.expr)
        self._history.append(str(self))
    
    def cuberoot(self):
        self.expr = sympy.Pow(self.expr, sympy.Rational(1, 3), evaluate = False)
        self._history.append(str(self))
        
    def setup_differentiation(self, math_ent = None):
        if self.in_derivation:
            raise MultipleDerivationError()
        if isinstance(math_ent, Expression):
            self.expr = sympy.Derivative(self.expr, math_ent.expr)
        else:
            deriv = Derivative(self.expr)
            self.expr = sympy.Derivative(self.expr, deriv.variable)
        self._history.append(str(self))
        self.in_derivation = True
    
    def differentiate_no_method(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        self.expr = self.expr.doit()
        self._history.append(str(self))
        self.in_derivation = False
    
    def product_rule(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        function_form, symbolic_form, substitutions = Derivative(self.expr.args[0], self.expr.args[1]).product_rule()
        if function_form == None and symbolic_form == None:
            return
        for sub in substitutions:
            self._history.append(sympy.srepr(sub))
        size = 1
        if function_form is not None:
            self._history.append(sympy.srepr(function_form))
            size += 1
        self._history.append(str(symbolic_form))
        self.expr = symbolic_form
        self.in_derivation = False
        return len(substitutions) + size
    
    def quotient_rule(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        function_form, symbolic_form, substitutions = Derivative(self.expr.args[0], self.expr.args[1]).quotient_rule()
        if function_form == None and symbolic_form == None:
            return
        for sub in substitutions:
            self._history.append(sympy.srepr(sub))
        size = 1
        if function_form is not None:
            self._history.append(sympy.srepr(function_form))
            size += 1
        self._history.append(str(symbolic_form))
        self.expr = symbolic_form
        self.in_derivation = False
        return len(substitutions) + size
    
    def power_rule(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        _, symbolic_form, substitutions = Derivative(self.expr.args[0], self.expr.args[1]).power_rule()
        for sub in substitutions:
            self._history.append(sympy.srepr(sub))
        self._history.append(str(symbolic_form))
        self.expr = symbolic_form
        self.in_derivation = False
        return len(substitutions) + 1
    
    def exponential_rule(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        function_form, symbolic_form, substitutions = Derivative(self.expr.args[0], self.expr.args[1]).exponential_rule()
        for sub in substitutions:
            self._history.append(sympy.srepr(sub))
        self._history.append(sympy.srepr(function_form))
        self._history.append(str(symbolic_form))
        self.expr = symbolic_form
        self.in_derivation = False
        return len(substitutions) + 2
    
    def chain_rule(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        _, symbolic_form, substitutions = Derivative(self.expr.args[0], self.expr.args[1]).chain_rule()
        for sub in substitutions:
            self._history.append(sympy.srepr(sub))
        self._history.append(sympy.srepr(symbolic_form))
        self.expr = symbolic_form
        self.in_derivation = False
        return len(substitutions) + 1
    
    def setup_integration(self, math_ent = None):
        if self.in_integration:
            raise MultipleIntegrationError()
        
        if isinstance(math_ent, Expression):
            self.expr = sympy.Integral(self.expr, math_ent.expr)
        else:
            integ = Integral(self.expr)
            self.expr = sympy.Integral(self.expr, integ.variable)
        self._history.append(str(self))
        self.in_integration = True
            
    def integrate_no_steps(self):
        if not self.in_integration:
            raise IntegralSetupError()
        self.expr = self.expr.doit()
        self._history.append(str(self))
        self.in_integration = False
    
    def integrate_with_steps(self):
        if not self.in_integration:
            raise IntegralSetupError()
        
        integral_obj = Integral(self.expr.args[0], self.expr.args[1])
        integral_obj.steps_to_expr(integral_obj.get_steps(), show_preview=False)
        
        str_steps = [str(step) for step in integral_obj.steps]
        self._history.extend(str_steps)
        self.expr = integral_obj.get_result()
        self.in_integration = False
        
    def simplify(self, *args):
        self.expr = sympy.simplify(self.expr)
        self._history.append(str(self))
        
    def factor_out(self, math_ent):
        if isinstance(math_ent, Expression):
            self.expr = sympy.collect(self.expr, math_ent.expr)
            self._history.append(str(self))
    
    def factor_out_all(self):
        self.expr = sympy.factor(self.expr)
        self._history.append(str(self))
    
    def distribute(self):
        self.expr = sympy.expand(self.expr)
        self._history.append(str(self))
        
    
    def latexify(self, index : int = -1) -> str:
        if index < 0:
            return sympy.latex(self.expr)
        else:
            try:
                expr = MathEnt.evaluate(self._history[index])
                return sympy.latex(expr)
            except:
                if MathEnt.is_expr(self._history[index]):
                    return sympy.latex(Expression(self._history[index]).expr)
                else:
                    equation = self._history[index].split('=')
                    lhs = sympy.parse_expr(equation[0], evaluate = False, transformations='all')
                    rhs = sympy.parse_expr(equation[1], evaluate = False, transformations='all')
                    eq = sympy.Eq(
                        lhs,
                        rhs
                    )
                    return sympy.latex(eq)
    
    def __str__(self) -> str:
        return str(self.expr)
    
    def to_dict(self):
        return {
            "type": "Expression",
            "current_eq": str(self),
            "history": self._history
        }
    
    def from_dict(data):
        obj = Expression(data["current_eq"])
        obj._history = data["history"]
        return obj