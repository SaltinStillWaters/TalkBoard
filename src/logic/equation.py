from .math_ent import MathEnt
import sympy
from .expression import Expression
from .derivatives import Derivative
from .integrals import Integral
from .math_errors import MultipleDerivationError, MultipleIntegrationError, DerivativeSetupError, IntegralSetupError

class Equation(MathEnt):
    def __init__(self, equation: str = ""):
        super().__init__()
        try:
            self.eq = MathEnt.evaluate(equation)
        except:
            equation = equation.split('=')
            lhs = sympy.parse_expr(equation[0], evaluate = False, transformations='all')
            rhs = sympy.parse_expr(equation[1], evaluate = False, transformations='all')
            self.eq = sympy.Eq(
                lhs,
                rhs
            )
        self._history = [str(self)]
        
        self.in_derivation = False
        self.in_integration = False
        if isinstance(self.eq.rhs, sympy.Derivative):
            self.in_derivation = True
        elif isinstance(self.eq.rhs, sympy.Integral):
            self.in_integration = True
    
    def add(self, math_ent : Expression, specifier = None):
        if isinstance(math_ent, Expression):
            if specifier is not None:
                if specifier == 'lhs':
                    self.eq = sympy.Eq(
                        sympy.parse_expr(f'({self.eq.lhs}) + ({math_ent.expr})', evaluate=False),
                        self.eq.rhs
                    )
                elif specifier == 'rhs':
                    self.eq = sympy.Eq(
                        self.eq.lhs, 
                        sympy.parse_expr(f'({self.eq.rhs}) + ({math_ent.expr})', evaluate=False),
                    )
            else:
                self.eq = sympy.Eq(
                    sympy.parse_expr(f'({self.eq.lhs}) + ({math_ent.expr})', evaluate=False),
                    sympy.parse_expr(f'({self.eq.rhs}) + ({math_ent.expr})', evaluate=False),
                )
            self._history.append(str(self))
    
    def sub(self, math_ent : Expression, specifier = None):
        if isinstance(math_ent, Expression):
            if specifier is not None:
                if specifier == 'lhs':
                    self.eq = sympy.Eq(
                        sympy.Add(self.eq.lhs, -math_ent.expr, evaluate=False),
                        self.eq.rhs
                    )
                elif specifier == 'rhs':
                    self.eq = sympy.Eq(
                        self.eq.lhs, 
                        sympy.Add(self.eq.rhs, -math_ent.expr, evaluate=False)
                    )
            else:
                self.eq = sympy.Eq(
                    sympy.Add(self.eq.lhs, -math_ent.expr, evaluate=False),
                    sympy.Add(self.eq.rhs, -math_ent.expr, evaluate=False)
                )
            self._history.append(str(self))
            
    def mult(self, math_ent : Expression, specifier = None):
        if isinstance(math_ent, Expression):
            if specifier is not None:
                if specifier == 'lhs':
                    self.eq = sympy.Eq(
                        sympy.parse_expr(f'({math_ent.expr}) * ({self.eq.lhs})', evaluate=False),
                        self.eq.rhs
                    )
                elif specifier == 'rhs':
                    self.eq = sympy.Eq(
                        self.eq.lhs, 
                        sympy.parse_expr(f'({math_ent.expr}) * ({self.eq.rhs})', evaluate=False),
                    )
            else:
                self.eq = sympy.Eq(
                    sympy.parse_expr(f'({math_ent.expr}) * ({self.eq.lhs})', evaluate=False),
                    sympy.parse_expr(f'({math_ent.expr}) * ({self.eq.rhs})', evaluate=False),
                )
            self._history.append(str(self))
    
    def div(self, math_ent : Expression, specifier = None):
        if isinstance(math_ent, Expression):
            if specifier is not None:
                if specifier == 'lhs':
                    self.eq = sympy.Eq(
                        sympy.parse_expr(f'({self.eq.lhs}) / ({math_ent.expr})', evaluate=False),
                        self.eq.rhs
                    )
                elif specifier == 'rhs':
                    self.eq = sympy.Eq(
                        self.eq.lhs, 
                        sympy.parse_expr(f'({self.eq.rhs}) / ({math_ent.expr})', evaluate=False),
                    )
            else:
                self.eq = sympy.Eq(
                    sympy.parse_expr(f'({self.eq.lhs}) / ({math_ent.expr})', evaluate=False),
                    sympy.parse_expr(f'({self.eq.rhs}) / ({math_ent.expr})', evaluate=False),
                )
            self._history.append(str(self))
    
    def raise_to(self, math_ent : Expression, specifier = None):
        if isinstance(math_ent, Expression):
            if specifier is not None:
                if specifier == 'lhs':
                    self.eq = sympy.Eq(
                        sympy.Pow(self.eq.lhs, math_ent.expr, evaluate = False), 
                        self.eq.rhs
                    )
                elif specifier == 'rhs':
                    self.eq = sympy.Eq(
                        self.eq.lhs, 
                        sympy.Pow(self.eq.rhs, math_ent.expr, evaluate = False)
                    )
            else:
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
        
    def setup_differentiation(self, math_ent : Expression = None):
        if self.in_derivation:
            raise MultipleDerivationError()
        if isinstance(math_ent, Expression):
            self.eq = sympy.Eq(
                sympy.Derivative(self.eq.lhs, math_ent.expr),
                sympy.Derivative(self.eq.rhs, math_ent.expr)
            )
        else:
            deriv = Derivative(self.eq.rhs)
            self.eq = sympy.Eq(
                sympy.Derivative(self.eq.lhs, deriv.variable),
                sympy.Derivative(self.eq.rhs, deriv.variable)
            )
        self._history.append(str(self))
        self.in_derivation = True
    
    def differentiate_no_method(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        self.eq = sympy.Eq(
            self.eq.lhs, 
            self.eq.rhs.doit()
        )
        self._history.append(str(self))
        self.in_derivation = False
            
    def product_rule(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        function_form, symbolic_form, substitutions = Derivative(self.eq.rhs.args[0], self.eq.rhs.args[1]).product_rule()
        if function_form == None and symbolic_form == None:
            return
        for sub in substitutions:
            self._history.append(sympy.srepr(sub))
        
        size = 1
        if function_form is not None:
            self._history.append(sympy.srepr(sympy.Eq(self.eq.lhs, function_form)))
            size += 1
        self._history.append(str(self.eq.lhs) + '=' + str(symbolic_form))
        self.eq = sympy.Eq(
            self.eq.lhs,
            symbolic_form
        )
        self.in_derivation = False
        return len(substitutions) + size
    
    def quotient_rule(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        function_form, symbolic_form, substitutions = Derivative(self.eq.rhs.args[0], self.eq.rhs.args[1]).quotient_rule()
        if function_form == None and symbolic_form == None:
            return
        for sub in substitutions:
            self._history.append(sympy.srepr(sub))
            
        size = 1
        if function_form is not None:
            self._history.append(sympy.srepr(sympy.Eq(self.eq.lhs, function_form)))
            size += 1
        self._history.append(str(self.eq.lhs) + '=' + str(symbolic_form))
        self.eq = sympy.Eq(
            self.eq.lhs,
            symbolic_form
        )
        self.in_derivation = False
        return len(substitutions) + size
    
    def power_rule(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        _, symbolic_form, substitutions = Derivative(self.eq.rhs.args[0], self.eq.rhs.args[1]).power_rule()
        for sub in substitutions:
            self._history.append(sympy.srepr(sub))
        self._history.append(str(self.eq.lhs) + '=' + str(symbolic_form))
        self.eq = sympy.Eq(
            self.eq.lhs,
            symbolic_form
        )
        self.in_derivation = False
        return len(substitutions) + 1
    
    def exponential_rule(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        function_form, symbolic_form, substitutions = Derivative(self.eq.rhs.args[0], self.eq.rhs.args[1]).exponential_rule()
        for sub in substitutions:
            self._history.append(sympy.srepr(sub))
        self._history.append(sympy.srepr(sympy.Eq(self.eq.lhs, function_form)))
        self._history.append(str(self.eq.lhs) + '=' + str(symbolic_form))
        self.eq = sympy.Eq(
            self.eq.lhs,
            symbolic_form
        )
        self.in_derivation = False
        return len(substitutions) + 2
    
    def chain_rule(self):
        if not self.in_derivation:
            raise DerivativeSetupError()
        _, symbolic_form, substitutions = Derivative(self.eq.rhs.args[0], self.eq.rhs.args[1]).chain_rule()
        for sub in substitutions:
            self._history.append(sympy.srepr(sub))
        self.eq = sympy.Eq(
            self.eq.lhs,
            symbolic_form
        )
        self._history.append(sympy.srepr(self.eq))
        self.in_derivation = False
        return len(substitutions) + 1
    
    def setup_integration(self, math_ent : Expression = None):
        if self.in_integration:
            raise MultipleIntegrationError()
        if isinstance(math_ent, Expression):
            self.eq = sympy.Eq(
                sympy.Integral(self.eq.lhs, math_ent.expr), 
                sympy.Integral(self.eq.rhs, math_ent.expr)
            )
        else:
            integ = Integral(self.eq.rhs)
            self.eq = sympy.Eq(
                sympy.Integral(self.eq.lhs, integ.variable), 
                sympy.Integral(self.eq.rhs, integ.variable)
            )
        self._history.append(str(self))
        self.in_integration = True
         
    def integrate_no_steps(self):
        if not self.in_integration:
            raise IntegralSetupError()
        C = sympy.Symbol('c')
        self.eq = sympy.Eq(
            self.eq.lhs, 
            sympy.Add(Expression('('+str(self.eq.rhs.doit())+')').expr, C, evaluate = False)
        )
        self._history.append(str(self))
        self.in_integration = False
    
    def integrate_with_steps(self):
        if not self.in_integration:
            raise IntegralSetupError()
        
        integral_obj = Integral(self.eq.rhs.args[0], self.eq.rhs.args[1][0])
        integral_obj.steps_to_expr(integral_obj.get_steps())
        
        str_steps = [str(step) for step in integral_obj.steps]
        self._history.extend(str_steps)
        self._history.append(str(self.eq.lhs) + '=' + str(integral_obj.get_result()))
        self.eq = sympy.Eq(
            sympy.parse_expr(str(self.eq.lhs), evaluate = False),
            sympy.parse_expr(str(integral_obj.get_result()), evaluate = False)
        )
    
    def simplify(self, specifier = None):
        if specifier is not None:
            if specifier == 'lhs':
                self.eq = sympy.Eq(
                    sympy.simplify(self.eq.lhs),
                    self.eq.rhs
                )
            elif specifier == 'rhs':
                self.eq = sympy.Eq(
                    self.eq.lhs, 
                    sympy.simplify(self.eq.rhs)
                )
            elif specifier == 'both':
                self.eq = sympy.Eq(
                    sympy.simplify(self.eq.lhs), 
                    sympy.simplify(self.eq.rhs)
                )
        else:
            self.eq = sympy.Eq(
                self.eq.lhs, 
                sympy.simplify(self.eq.rhs)
            )
        self._history.append(str(self))
        
    def factor_out(self, math_ent):
        if isinstance(math_ent, Expression):
            self.eq = sympy.Eq(sympy.collect(self.eq.lhs, math_ent.expr), sympy.collect(self.eq.rhs, math_ent.expr))
            self._history.append(str(self))
    
    def factor_out_all(self):
        self.eq = sympy.Eq(sympy.factor(self.eq.lhs), sympy.factor(self.eq.rhs))
        self._history.append(str(self))
    
    def distribute(self):
        self.eq = sympy.Eq(sympy.expand(self.eq.lhs), sympy.expand(self.eq.rhs))
        self._history.append(str(self))
    
    def latexify(self, index : int = -1) -> str:
        if index < 0:
            return sympy.latex(self.eq)
        else:
            try:
                eq = MathEnt.evaluate(self._history[index])
                return sympy.latex(eq)
            except:
                if MathEnt.is_eq(self._history[index]):
                    return sympy.latex(Equation(self._history[index]).eq)
                else:
                    expr = sympy.parse_expr(self._history[index], evaluate = False, transformations='all')
                    return sympy.latex(expr)
    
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